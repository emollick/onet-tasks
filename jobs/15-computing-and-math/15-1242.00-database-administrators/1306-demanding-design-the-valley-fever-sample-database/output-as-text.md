# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## vf2402\_design\_memo.docx

[Open the file](output/vf2402_design_memo.docx) · Word document, 46 KB

**To:** Leilani Hawkins and Justin Ivanova, Palo Cristi Animal Health; Christina Gomez, Encanto  
**From:** Database Administrator, Encanto Veterinary Biorepository  
**For:** the model review on Friday, April 17, 2026

The model is ready to review. I built it on an empty PostgreSQL 16 database, loaded all the March 31 files into it and took the answers below from that load. A separate calculation made straight from the files gave the same answers. Three findings should not wait for the 17th:

- **15 vials were shipped that the owner's consent did not allow** (question 6 and Appendix A).

- **120 vials from dogs whose owners have withdrawn are still on hand.** Please treat them as on hold (Appendix B).

- **Your extract layout cannot take 433 of the 3,872 vials.** They go in a companion file unless you decide otherwise (decision 1).

#### Answers to the eight questions, close of business March 31, 2026

| **Question**                               | **Answer**                                                                                                                                                                                                                                                                                                                                                                             |
|--------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1\. Different dogs                         | **171 dogs** under 174 subject numbers. CHI-005 and MES-018 are one dog (Ace). FLG-004 and PHX-032 are one dog (Zeke). TUC-016 and FLG-019 are one dog (Finn). Ace and Zeke match on microchip. Finn matches on name, breed, sex, birth date and owner's phone, but his chip number is damaged in the workbook.                                                                        |
| 2\. Draws over 8 hours                     | **15 draws:** DR-20436, 20446, **20450**, 20579, 20586, 20630, 20695, 20726, **20748**, **20776**, **20796**, **20818**, 20863, 20906, 20914. Subtracting the times as written finds only 10. Tube cards from Chinle and Gallup are an hour ahead of Phoenix in summer, and that hour adds the five in bold.                                                                           |
| 3\. F-03, January 13                       | **635 vials** count as thawed. F-03 was warmer than -40 °C from 7:36 to 8:58 pm. 395 vials stayed throughout, and 240 were in the three boxes moved at 8:22, after 46 minutes. The 239 vials in the three boxes moved at 7:50 were out after 14 minutes and do not count.                                                                                                              |
| 4\. Thaws, vials on hand                   | None **1,691**; one **1,127**; two **305**; three **165**; four or more **28**. Total 3,316. The tally marks in the workbook would put 2,931 at none, because they leave out freezer failures and the thaws a vial inherits from its source.                                                                                                                                           |
| 5\. Could go to Rincon for genetic testing | **986 vials:** 757 serum (17 of them pooled), 215 whole blood, 14 DNA. Both the genetic and the other-laboratories box must be ticked, by every owner in the vial, with no withdrawal in force.                                                                                                                                                                                        |
| 6\. Shipped without consent                | **15 vials in 10 shipments**, listed in Appendix A. For 9, the owner had withdrawn: in 5 cases the withdrawal was already in the tracker on the ship date, in 4 it was not. Another 5 went to Rincon under form 1.2, which forbids it. For 1, no form covers the sample.                                                                                                               |
| 7\. Pool PL-07                             | **14 dogs, 1,400 µL.** Ace 350 (CHI-005 and MES-018), Dakota 300 (TUC-018), Nala 200 (PHX-027), Archie 150 (FLG-013), Rio 150 (FLG-015), Ruby 100 (GAL-002). The other 150 µL came from earlier pool PL-03: Luna (CHI-010), Cooper (MES-006) and Pepper (PHX-016) 26.1 each; Moose (TUC-010) 19.6; Bandit (FLG-002), Sadie (FLG-006), Archie (MES-003) and Copper (PHX-017) 13.0 each. |
| 8\. Month 6 IgG a quarter or less          | **72 subject numbers**, of 141 with both titers. MES-014 and CHI-006 could not be compared because one of their results reads "AC".                                                                                                                                                                                                                                                    |

##### Other things the data showed

- **F-02 also failed, and I found no sign that anyone noticed.** It was warmer than -40 °C for 52 minutes from 2:10 am on July 19, 2025, and no boxes were moved. All 568 vials in it count one thaw, and 494 of them are still on hand. They are included in answer 4. F-04 was too warm for 24 minutes on October 3, 2025, which is under the 30-minute limit.

- **Vials at four thaws or more are not to be used for serology (SOP-014, 4.6).** All 28 on hand are serum. Four others went to Palo Cristi for confirmatory serology already at four or more: HV004134 and HV004773 (SH-25-008), HV004176 (SH-25-013) and HV005211 (SH-25-026). You may want to look at those results again.

#### Design choices you should know about

The database has 21 main tables and 19 short lists of allowed values. Page 1 of the diagram shows the main tables. Appendix C shows what I kept and changed from Justin's list.

- **Every tube gets a permanent number.** The HV label stays, but it goes back in the drawer and is used again: 275 labels have already been on two vials. A label alone cannot say which vial was thawed or shipped. The database also refuses to put a label on a second tube until 21 days after the first has left.

- **The dog and the subject number are separate.** A dog enrolled at two clinics is one dog with two numbers. Consent follows the dog: Zeke's owner withdrew under PHX-032, and that also stops the FLG-004 samples.

- **Every consent form is kept, not only the latest.** For each sample the database finds who owned the dog on the day of the draw, then which of that owner's forms covered it on the date you ask about. The two forms differ on withdrawal. Form 1.2 also stops serum already mixed with other dogs; form 2.0 does not.

- **Counts are worked out, never typed in.** Thaws, hours to the freezer, volume left and consent come from the events behind them, for any date.

- **Places are kept as a history.** We store which box a vial was in, which freezer the box was in, and from when to when. Without that, question 3 has no answer.

- **A pool keeps its ingredients and amounts,** so a pool made from another pool can be followed back to the dogs.

- **Times are stored as true moments.** The clinics, the receiving room and the freezer monitor run on three different clocks.

- **Corrections never overwrite.** The corrected IgG report points to the one it replaces, and both stay.

#### Running it for the next 18 months

- **As work happens:** new draws, vials, thaws, moves and shipments are entered as new rows. I tried a new week of entries, and also wrong ones, such as a label reused after 20 days. The right ones went in and the wrong ones were refused.

- **Each week:** the view open_item lists what needs attention, such as withdrawn vials still on hand or a draw with no consent form.

- **By the 5th of each month:** the extract view gives the main file in your layout, and a second view gives the companion. The freezer monitor file has to be loaded first (decision 7).

- **Each quarter:** the eight queries run again with a new date, freezer, evening or pool set at the top.

#### What we need you to decide

The last column is what the model does now. It stands unless you tell us otherwise.

|     | **Decision**                                                                                                                                                                                                                                                                                                | **Who**            | **What the model does now**                                                                                                                                                                                                                                                                                            |
|-----|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1   | **The monthly extract.** Four groups of vials would get the file rejected or force us to write something untrue: 260 older vials whose label is now on a newer one, 157 vials of pooled serum, 11 mixing tubes, and 5 vials with no consent form. Is a companion file acceptable until your August release? | Leilani            | 3,439 vials go in the main file and 433 in the companion, each with the reason. In 99 rows of the main file PARENT_ID is blank because the parent is in the companion. When a label is reused, its older vial moves there too. I suggest the August layout use our permanent number as VIAL_ID and allow pooled serum. |
| 2   | **CONSENT_OK.** The layout does not say what it means. Is our reading right?                                                                                                                                                                                                                                | Leilani            | Y if a form covers the sample and no withdrawal has stopped it. It says nothing about genetic testing or other laboratories.                                                                                                                                                                                           |
| 3   | **The 120 withdrawn vials.** May we destroy them? 15 are serum from pool PL-04. They are included because one owner in that pool (MES-009) withdrew under form 1.2.                                                                                                                                         | Leilani, Christina | Shows them as stopped. Nothing in the database destroys or blocks a vial; someone has to act.                                                                                                                                                                                                                          |
| 4   | **Draw DR-20635 (MES-012).** It was taken after the dog changed hands and before the new owner signed, and the new owner did not tick earlier samples. One vial was shipped; four are on hand. Ask the owner, or destroy?                                                                                   | Leilani            | Treats all five as not allowed for any use.                                                                                                                                                                                                                                                                            |
| 5   | **Clinic clocks.** Please ask Chinle and Gallup whether their cards show local time with daylight saving.                                                                                                                                                                                                   | Leilani            | Assumes yes. The trips fit: with that hour added, summer and winter take about the same time. If the answer is no, question 2 becomes 10. In the extract, DRAW_DTTM stays as written on the card, so HOURS_TO_FREEZE can differ by an hour from the two times beside it.                                               |
| 6   | **Microchips.** 37 numbers lost their last nine digits in the workbook and 4 dogs have none. Can the clinics read them again, Finn's two entries (TUC-016, FLG-019) first?                                                                                                                                  | Leilani            | Keeps the damaged numbers aside and does not match on them. More matches would lower the number of dogs.                                                                                                                                                                                                               |
| 7   | **Freezer monitor file.** It is exported each quarter. Can we have it each month?                                                                                                                                                                                                                           | Christina          | Works with any file loaded. Without the latest one, THAW_CT can be too low.                                                                                                                                                                                                                                            |
| 8   | **Two readings.** "AC" means no titer could be read. "Assay development" at Dos Cabezas needs only the other-laboratories tick.                                                                                                                                                                             | Leilani            | Uses both readings. If the second is wrong, more of the 54 vials sent there join question 6.                                                                                                                                                                                                                           |

#### Appendix A. Vials shipped that the consent did not allow (question 6)

| **Shipment** | **Shipped** | **Label** | **Reason**                                                                 | **Withdrawal in the tracker that day?** |
|--------------|-------------|-----------|----------------------------------------------------------------------------|-----------------------------------------|
| SH-25-006    | 2025-02-26  | HV004546  | PHX-018. Form 1.2: no genetic testing, no other labs.                      | Does not apply                          |
| SH-25-010    | 2025-05-20  | HV004301  | MES-009. Owner withdrew, notice 2025-05-06.                                | No, entered 2025-06-09                  |
| SH-25-010    | 2025-05-20  | HV004302  | MES-009. Owner withdrew, notice 2025-05-06.                                | No, entered 2025-06-09                  |
| SH-25-011    | 2025-05-27  | HV005573  | MES-009. Owner withdrew, notice 2025-05-06. Pooled serum, PL-04; form 1.2. | No, entered 2025-06-09                  |
| SH-25-018    | 2025-08-05  | HV005574  | MES-009. Owner withdrew, notice 2025-05-06. Pooled serum, PL-04; form 1.2. | Yes, entered 2025-06-09                 |
| SH-25-025    | 2025-10-07  | HV004155  | FLG-004. Owner withdrew, notice 2025-09-23.                                | Yes, entered 2025-09-24                 |
| SH-25-025    | 2025-10-07  | HV004156  | FLG-004. Owner withdrew, notice 2025-09-23.                                | Yes, entered 2025-09-24                 |
| SH-25-027    | 2025-10-28  | HV005560  | TUC-017. Owner withdrew, notice 2025-10-14.                                | No, entered 2025-11-06                  |
| SH-25-029    | 2025-11-11  | HV004445  | FLG-008. Form 1.2: no genetic testing, no other labs.                      | Does not apply                          |
| SH-25-029    | 2025-11-11  | HV004753  | FLG-008. Form 1.2: no genetic testing, no other labs.                      | Does not apply                          |
| SH-25-031    | 2025-11-18  | HV005929  | PHX-038. Owner withdrew, notice 2025-11-04.                                | Yes, entered 2025-11-06                 |
| SH-25-031    | 2025-11-18  | HV006921  | PHX-038. Owner withdrew, notice 2025-11-04.                                | Yes, entered 2025-11-06                 |
| SH-25-032    | 2025-12-02  | HV004124  | TUC-004. Form 1.2: no genetic testing, no other labs.                      | Does not apply                          |
| SH-25-032    | 2025-12-02  | HV004125  | TUC-004. Form 1.2: no genetic testing, no other labs.                      | Does not apply                          |
| SH-25-036    | 2025-12-16  | HV005537  | MES-012. New owner had not signed for this sample.                         | Does not apply                          |

HV004155 and HV004156 carry the number FLG-004. The withdrawal was entered under PHX-032, the same dog's other number, so a check by subject number would have missed it. HV004124 and HV004125 were drawn while TUC-004's first owner had the dog; the new owner's form does not reach them.

#### Appendix B. Vials on hand that a withdrawal has stopped

| **Subject number** | **Notice received** | **Form** | **Vials on hand** | **Serum** | **Whole blood** | **Remark**                 |
|--------------------|---------------------|----------|-------------------|-----------|-----------------|----------------------------|
| FLG-004            | 2025-09-23          | 2.0      | 16                | 10        | 6               | Same dog as PHX-032        |
| PHX-032            | 2025-09-23          | 2.0      | 7                 | 6         | 1               |                            |
| GAL-012            | 2026-01-22          | 2.0      | 19                | 13        | 6               | None destroyed yet         |
| MES-001            | 2025-09-19          | 1.2      | 9                 | 6         | 3               |                            |
| MES-005            | 2025-07-10          | 1.2      | 10                | 8         | 2               |                            |
| MES-009            | 2025-05-06          | 1.2      | 3                 | 1         | 2               | Own vials                  |
| MES-009            | 2025-05-06          | 1.2      | 15                | 15        | 0               | Pooled serum, PL-04        |
| PHX-015            | 2025-08-12          | 1.2      | 3                 | 2         | 1               | First owner's samples only |
| PHX-022            | 2025-11-28          | 1.2      | 16                | 11        | 5               |                            |
| PHX-035            | 2026-02-10          | 2.0      | 8                 | 4         | 4               |                            |
| PHX-038            | 2025-11-04          | 2.0      | 4                 | 3         | 1               |                            |
| TUC-001            | 2025-05-28          | 2.0      | 5                 | 5         | 0               |                            |
| TUC-017            | 2025-10-14          | 2.0      | 5                 | 3         | 2               |                            |
| **Total**          |                     |          | **120**           | **87**    | **33**          |                            |

The view open_item lists them by label. It also lists draws without consent, microchips to read again and missing records, and is meant to be run every week.

#### Appendix C. What changed from Justin's list

| **Justin's table** | **What I did**                                                                                                                                                                                           | **Why**                                                                                                                                                                                                        |
|--------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| DOG                | Split into dog, subject, owner, owner_number and dog_ownership. Consent moved to signed_consent and consent_withdrawal. Microchip is text.                                                               | One row for each subject number counts three dogs twice. "Latest form" and "current owner" give the wrong answer for samples taken earlier. Storing microchips as numbers is the likely reason 37 lost digits. |
| DRAW               | Kept. Times carry their time zone. HoursToFreezer is worked out.                                                                                                                                         | A stored difference of written times misses five late draws.                                                                                                                                                   |
| VIAL               | Kept, with a permanent key instead of the label. SubjectID, LeftUL, ThawCount, Freezer, Box and Position are worked out or moved to vial_placement and box_placement. ParentLabel became source_vial_id. | Labels repeat. "Add one each time" misses freezer failures and inherited thaws. A pooled vial has no single subject. The freezer changes when the box moves.                                                   |
| POOL               | Vials became pool_ingredient, one row for each vial with its volume.                                                                                                                                     | A list in one field cannot carry volumes or be checked.                                                                                                                                                        |
| SHIPMENT           | Kept. Laboratory and purpose carry what the consent must allow. ShipmentNo stays on the vial, as you had it.                                                                                             | A vial ships whole and once, so no extra table is needed.                                                                                                                                                      |
| TITER              | Became serology_report, by draw and test, with corrections linked. Printed results are kept beside the number used to compare.                                                                           | One number for each visit loses the 19 corrections, "\<", "\>=" and "AC".                                                                                                                                      |

#### Appendix D. Rules: what the database refuses, and what is left to people

Constraints hold most rules: one vial in a position, one freezer for a box at a time, label rest of 21 days, box and vial of the same sample type, one owner of a dog at a time, ticks present on form 2.0 and absent on 1.2, shipped vials tied to a shipment of the same date, one current result for each draw and test.

##### Triggers, used where a rule looks at more than one row

| **Trigger**        | **Table**       | **What it does**                                                                                                                                          |
|--------------------|-----------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------|
| vial_source_tr     | vial            | Refuses DNA from anything but whole blood, serum from anything but serum or a mixing tube, a source not in stock at the time, or more than was left in it |
| pool_ingredient_tr | pool_ingredient | Refuses anything but serum, a vial not in stock when the pool was mixed, or more than was left in it                                                      |
| thaw_tr            | thaw            | Refuses a thaw dated before the vial was made or after it left                                                                                            |
| vial_placement_tr  | vial_placement  | Refuses a position dated before the vial was made or after it left                                                                                        |
| vial_departure_tr  | vial            | Frees the position when a vial ships, is used up or is destroyed                                                                                          |
| signed_consent_tr  | signed_consent  | Refuses a form signed by someone who did not own the dog that day                                                                                         |

##### Rules left to the application or to people

- Check consent before pulling vials (SOP-014, 7.2). The database gives the answer for any vial and date, but does not block the shipment. It has to hold the 15 that already happened. The screen used to pull vials should refuse them.

- Destroy withdrawn vials; get a new owner's signature before the next draw; keep vials at four thaws or more out of serology.

- Match a new subject number to a dog already in the study. The database refuses the same full microchip on two dogs. Without a chip, someone must compare the details.

- Log every thaw, record the volume taken for each fill and extraction, and give every vial a position. Missing records are reported in open_item, not refused.

- Ship a vial whole (7.1), fill three to five serum vials (1.4) and freeze within 8 hours (1.5). Late draws are reported, not refused.

##### Notes on the load and the standard

- The volume taken from the source is not known for 76 vials: 73 DNA vials whose blood vial is now used up, and 3 vials filled from HV004039, where the workbook shows 500 µL taken from a 400 µL vial.

- The workbook gives only a date for a vial leaving, so the trial load closes its position at the end of that day. No thaw count depends on this.

- monthly_extract covers the last full month. For another month, run SET vf2402.extract_period_end = '2026-03-31' first. On the March data the extract and companion together took about one second.

- The extract view uses capital letters for its column names because layout 1.4 does. In two foreign keys a date column keeps its own name: vial.left_on points to shipment.shipped_on, and vial.made_at to pool.mixed_at. These are the only departures from DB-STD-03.

## vf2402\_dictionary.xlsx

[Open the file](output/vf2402_dictionary.xlsx) · Excel workbook, 39 KB

**Sheet: Data dictionary**

| Table | Column | Type | May be empty | Meaning | Allowed values | Example from the real data | Source | Key |
|---|---|---|---|---|---|---|---|---|
| clinic | clinic\_id | text | No | Three letter clinic code that starts each subject number. Comes from outside. | Three capital letters | CHI | VF-24-02\_sample\_workbook.xlsx, Clinics: Code | Primary key; from outside |
| clinic | clinic\_name | text | No | Name of the clinic. | Any text, no two alike | Canyon Mouth Veterinary Clinic | VF-24-02\_sample\_workbook.xlsx, Clinics: Clinic |   |
| clinic | street\_address | text | No | Street address. | Any text | US Hwy 191, mile 447 | VF-24-02\_sample\_workbook.xlsx, Clinics: Address |   |
| clinic | town | text | No | Town. | Any text | Chinle | VF-24-02\_sample\_workbook.xlsx, Clinics: Town |   |
| clinic | state\_code | text | No | Two letter state. | Two capital letters | AZ | VF-24-02\_sample\_workbook.xlsx, Clinics: State |   |
| clinic | zip\_code | text | No | ZIP code, kept as text so leading zeros stay. | Five digits | 86503 | VF-24-02\_sample\_workbook.xlsx, Clinics: ZIP |   |
| clinic | phone\_number | text | No | Clinic phone. | Any text | 928-555-0171 | VF-24-02\_sample\_workbook.xlsx, Clinics: Phone |   |
| clinic | signed\_up\_on | date | No | Day the clinic joined the study. | Any date | 2024-03-25 | VF-24-02\_sample\_workbook.xlsx, Clinics: Signed up |   |
| clinic | time\_zone\_id | text | No | The clock on the clinic wall. Tube cards are written by this clock. CHI and GAL are an hour ahead of Phoenix from March to November. | Must match time\_zone.time\_zone\_id: America/Denver, America/Phoenix | America/Denver | Not in the files. Worked out from the town: CHI (Navajo Nation) and GAL (New Mexico) keep daylight saving. To be confirmed by the two clinics. | Foreign key |
| dog | dog\_id | integer | No | Dog number in this database. Generated. | Whole number | 1 | Generated by the database | Primary key; generated |
| dog | dog\_name | text | No | Name of the dog. | Any text | Ace | VF-24-02\_sample\_workbook.xlsx, Dogs: Dog |   |
| dog | breed\_id | integer | No | Breed. | Must match breed.breed\_id | 11 | VF-24-02\_sample\_workbook.xlsx, Dogs: Breed | Foreign key |
| dog | sex\_status\_id | text | No | Sex, and whether spayed or neutered. | Must match sex\_status.sex\_status\_id: F, FS, M, MN | FS | VF-24-02\_sample\_workbook.xlsx, Dogs: Sex | Foreign key |
| dog | birth\_date | date | No | Birth date given by the owner. | Any date | 2022-07-18 | VF-24-02\_sample\_workbook.xlsx, Dogs: Birth date |   |
| dog | microchip\_number | text | Yes | Full 15 digit microchip number. Empty if the dog has none on file or the copy we have lost its last nine digits. | 15 digits, not ending in nine zeros. No two dogs alike | 985112993709465 | VF-24-02\_sample\_workbook.xlsx, Dogs: Microchip, only where all 15 digits are there |   |
| subject | subject\_id | text | No | Subject number on the enrolment list. Comes from outside (the clinic). | Clinic code, hyphen, three digits | PHX-001 | VF-24-02\_sample\_workbook.xlsx, Dogs: Subject no. | Primary key; from outside |
| subject | dog\_id | integer | No | The dog this subject number belongs to. | Must match dog.dog\_id | 2 | Worked out by matching microchip, or name, breed, birth date, sex and owner phone | Foreign key |
| subject | dog\_match\_basis\_id | text | No | How we decided it is that dog. | Must match dog\_match\_basis.dog\_match\_basis\_id: DETAILS, FIRST, MICROCHIP | FIRST | Records which of those matched | Foreign key |
| subject | clinic\_id | text | No | Clinic that enrolled the dog and takes its draws under this number. | Must match clinic.clinic\_id | PHX | VF-24-02\_sample\_workbook.xlsx, Dogs: Clinic | Foreign key |
| subject | enrolled\_on | date | No | Day of enrolment. | Any date | 2024-03-19 | VF-24-02\_sample\_workbook.xlsx, Dogs: Enrolled |   |
| subject | enrolment\_weight\_kg | numeric(5,1) | No | Weight on the day of enrolment, in kilograms. | More than 0 | 60.9 | VF-24-02\_sample\_workbook.xlsx, Dogs: Weight kg at enrolment |   |
| subject | microchip\_as\_recorded | text | Yes | Microchip number exactly as it stood in the workbook, including the 37 whose last nine digits became zeros. Kept until the chips are read again. | Any text | 985112969534361 | VF-24-02\_sample\_workbook.xlsx, Dogs: Microchip |   |
| owner | owner\_id | integer | No | Person number in this database. Generated. | Whole number | 1 | Generated by the database | Primary key; generated |
| owner | initials | text | No | Initials of the owner. | Any text | V.Z. | VF-24-02\_sample\_workbook.xlsx, Owners: Initials |   |
| owner | mobile\_phone\_number | text | No | Mobile number. Personal data. | Any text | 623-555-xxxx (last four digits masked) | VF-24-02\_sample\_workbook.xlsx, Owners: Mobile |   |
| owner\_number | owner\_number\_id | text | No | Owner number on the consent form. Comes from outside. | OW- and four digits | OW-1005 | VF-24-02\_sample\_workbook.xlsx, Owners: Owner no. | Primary key; from outside |
| owner\_number | owner\_id | integer | No | The person the number belongs to. | Must match owner.owner\_id | 1 | Worked out: owner numbers with the same initials and mobile number are one person | Foreign key |
| owner\_number | town | text | No | Town given when this owner number was issued. | Any text | Phoenix | VF-24-02\_sample\_workbook.xlsx, Owners: Town |   |
| owner\_number | state\_code | text | No | State given when this owner number was issued. | Two capital letters | AZ | VF-24-02\_sample\_workbook.xlsx, Owners: State |   |
| owner\_number | zip\_code | text | No | ZIP code given when this owner number was issued. | Five digits | 85018 | VF-24-02\_sample\_workbook.xlsx, Owners: ZIP |   |
| dog\_ownership | dog\_ownership\_id | integer | No | Ownership number. Generated. | Whole number | 1 | Generated by the database | Primary key; generated |
| dog\_ownership | dog\_id | integer | No | The dog. | Must match dog.dog\_id | 31 | VF-24-02\_sample\_workbook.xlsx, Owner changes: Subject no., or Dogs: Subject no. for the first owner | Foreign key |
| dog\_ownership | owner\_id | integer | No | The owner during this time. | Must match owner.owner\_id | 49 | VF-24-02\_sample\_workbook.xlsx, Owner changes: To owner, or Dogs: Owner at enrolment for the first owner | Foreign key |
| dog\_ownership | owned\_from | date | Yes | Day the dog came to this owner. Empty for the owner at first enrolment. | No two ownerships of a dog may overlap | 2025-03-29 | VF-24-02\_sample\_workbook.xlsx, Owner changes: Changed hands |   |
| dog\_ownership | owned\_until | date | Yes | Day the dog went to the next owner; that day belongs to the next owner. Empty while still the owner. | After owned\_from | 2024-11-24 | VF-24-02\_sample\_workbook.xlsx, Owner changes: Changed hands, on the row of the earlier owner |   |
| dog\_ownership | ownership\_notice\_type\_id | text | Yes | How we learned the dog had come to this owner. Empty for the owner at first enrolment. | Must match ownership\_notice\_type.ownership\_notice\_type\_id: CLINIC\_PHONE, OWNER\_EMAIL, VISIT | VISIT | VF-24-02\_sample\_workbook.xlsx, Owner changes: How we heard | Foreign key |
| consent\_form\_version | consent\_form\_version\_id | text | No | Version printed on the form. Comes from outside (Palo Cristi). | Unique text | 1.2 | Printed on the form; consent\_tracker.csv: form\_version | Primary key; from outside |
| consent\_form\_version | in\_use\_from | date | No | First day the form was in use. | Any date | 2024-03-04 | owner\_consent\_forms\_1.2\_and\_2.0.pdf |   |
| consent\_form\_version | in\_use\_to | date | Yes | Last day the form was in use. Empty while it is the current form. | Not before in\_use\_from | 2025-01-12 | owner\_consent\_forms\_1.2\_and\_2.0.pdf |   |
| consent\_form\_version | has\_tick\_boxes | boolean | No | Yes if the owner ticks the extra uses. No for form 1.2, which forbids genetic testing and other laboratories outright. | Yes or no | no | owner\_consent\_forms\_1.2\_and\_2.0.pdf |   |
| consent\_form\_version | withdrawal\_stops\_pooled\_serum | boolean | No | Yes if a withdrawal also stops serum already mixed with other dogs (form 1.2, item 8). No if serum mixed before the notice stays in use (form 2.0, item 7). | Yes or no | yes | owner\_consent\_forms\_1.2\_and\_2.0.pdf |   |
| signed\_consent | signed\_consent\_id | integer | No | Consent number. Generated. | Whole number | 93 | Generated by the database | Primary key; generated |
| signed\_consent | tracker\_row\_number | integer | Yes | Row number in the old consent tracker. Empty for forms entered straight into this database. | Whole number, no two alike | 93 | consent\_tracker.csv: row |   |
| signed\_consent | subject\_id | text | No | Subject number written on the form. The form covers the dog, not only this number. | Must match subject.subject\_id | MES-016 | consent\_tracker.csv: subject\_no | Foreign key |
| signed\_consent | dog\_id | integer | No | The dog. Held here so the database can refuse a form whose subject number and ownership are for different dogs. | Must match dog\_ownership.dog\_id and subject.dog\_id | 91 | Follows from the subject number | Foreign key |
| signed\_consent | dog\_ownership\_id | integer | No | The ownership the form was signed under. The form covers only samples taken in that ownership. | Must match dog\_ownership.dog\_ownership\_id | 3 | Worked out from subject\_no and owner\_no | Foreign key |
| signed\_consent | owner\_number\_id | text | No | Owner number written on the form. | Must match owner\_number.owner\_number\_id | OW-1180 | consent\_tracker.csv: owner\_no | Foreign key |
| signed\_consent | consent\_form\_version\_id | text | No | Version of the form. | Must match consent\_form\_version.consent\_form\_version\_id | 2.0 | consent\_tracker.csv: form\_version | Foreign key |
| signed\_consent | consent\_signing\_reason\_id | text | No | Why the form was signed. | Must match consent\_signing\_reason.consent\_signing\_reason\_id: ENROLMENT, NEW\_OWNER, RE\_SIGNED | ENROLMENT | consent\_tracker.csv: comment | Foreign key |
| signed\_consent | signed\_on | date | No | Day the owner signed. The form covers samples from this day on. | A day in the ownership | 2025-01-13 | consent\_tracker.csv: signed |   |
| signed\_consent | allows\_genetic\_testing | boolean | Yes | Owner ticked genetic testing. Empty on form 1.2, which forbids it. | Yes or no | no | consent\_tracker.csv: genetic |   |
| signed\_consent | allows\_other\_laboratories | boolean | Yes | Owner ticked sending samples to laboratories other than Encanto and Palo Cristi. Empty on form 1.2, which forbids it. | Yes or no | yes | consent\_tracker.csv: other\_labs |   |
| signed\_consent | allows\_keeping\_after\_study | boolean | Yes | Owner ticked keeping samples after the study ends. Empty on form 1.2, which says nothing about it. | Yes or no | yes | consent\_tracker.csv: keep\_after\_study |   |
| signed\_consent | covers\_earlier\_samples | boolean | Yes | Owner ticked that the form also covers samples already taken while they owned the dog. Empty on form 1.2, which does not offer it. | Yes or no | no | consent\_tracker.csv: covers\_earlier\_samples |   |
| signed\_consent | has\_tick\_boxes | boolean | No | Worked out from the ticks. Lets the database check that ticks are present on form 2.0 and absent on form 1.2. | Must match consent\_form\_version.has\_tick\_boxes | yes | Worked out by the database from the ticks | Foreign key |
| consent\_withdrawal | consent\_withdrawal\_id | integer | No | Withdrawal number. Generated. | Whole number | 1 | Generated by the database | Primary key; generated |
| consent\_withdrawal | subject\_id | text | No | Subject number the notice was entered against. | Must match subject.subject\_id | MES-001 | consent\_tracker.csv: subject\_no | Foreign key |
| consent\_withdrawal | dog\_id | integer | No | The dog. Held here so the database can refuse a subject number and ownership that are for different dogs. | Must match dog\_ownership.dog\_id and subject.dog\_id | 1 | Follows from the subject number | Foreign key |
| consent\_withdrawal | dog\_ownership\_id | integer | No | The ownership the notice ends consent for. | Must match dog\_ownership.dog\_ownership\_id | 169 | Worked out from subject\_no and owner\_no | Foreign key |

… (120 more rows in the original file)

**Sheet: Source map**

| File | Tab | Source column | Goes to | How it is carried, or why it is not |
|---|---|---|---|---|
| VF-24-02\_sample\_workbook.xlsx | Notes | (text in column A) | Not carried over | A description of the workbook, not data. The codes it explains are in sample\_type; what each column means is in the dictionary. |
| VF-24-02\_sample\_workbook.xlsx | Clinics | Code | clinic.clinic\_id | As is |
| VF-24-02\_sample\_workbook.xlsx | Clinics | Clinic | clinic.clinic\_name | As is |
| VF-24-02\_sample\_workbook.xlsx | Clinics | Address | clinic.street\_address | As is |
| VF-24-02\_sample\_workbook.xlsx | Clinics | Town | clinic.town | As is. Also used to set clinic.time\_zone\_id |
| VF-24-02\_sample\_workbook.xlsx | Clinics | State | clinic.state\_code | As is |
| VF-24-02\_sample\_workbook.xlsx | Clinics | ZIP | clinic.zip\_code | As text |
| VF-24-02\_sample\_workbook.xlsx | Clinics | Phone | clinic.phone\_number | As is |
| VF-24-02\_sample\_workbook.xlsx | Clinics | Signed up | clinic.signed\_up\_on | As is |
| VF-24-02\_sample\_workbook.xlsx | Dogs | Subject no. | subject.subject\_id | As is. 174 subject numbers become 171 rows in dog |
| VF-24-02\_sample\_workbook.xlsx | Dogs | Clinic | subject.clinic\_id | As is |
| VF-24-02\_sample\_workbook.xlsx | Dogs | Enrolled | subject.enrolled\_on | As is |
| VF-24-02\_sample\_workbook.xlsx | Dogs | Dog | dog.dog\_name | As is |
| VF-24-02\_sample\_workbook.xlsx | Dogs | Breed | dog.breed\_id | Matched to breed. Lab = Labrador Retriever, Pit Bull = Pit Bull Terrier, Ger. Shepherd = German Shepherd, Golden Ret. = Golden Retriever |
| VF-24-02\_sample\_workbook.xlsx | Dogs | Sex | dog.sex\_status\_id | F spayed and FS = FS; M neutered and MN = MN; F and M as is |
| VF-24-02\_sample\_workbook.xlsx | Dogs | Birth date | dog.birth\_date | As is |
| VF-24-02\_sample\_workbook.xlsx | Dogs | Microchip | subject.microchip\_as\_recorded; dog.microchip\_number | As written goes to subject. The dog gets it only if all 15 digits are there (133). 37 lost their last nine digits and 4 are blank |
| VF-24-02\_sample\_workbook.xlsx | Dogs | Weight kg at enrolment | subject.enrolment\_weight\_kg | As is |
| VF-24-02\_sample\_workbook.xlsx | Dogs | Owner at enrolment | dog\_ownership.owner\_id; signed\_consent.owner\_number\_id | The person, through owner\_number. Same number as on the first form for all 174 |
| VF-24-02\_sample\_workbook.xlsx | Owners | Owner no. | owner\_number.owner\_number\_id | As is. 181 numbers become 178 people |
| VF-24-02\_sample\_workbook.xlsx | Owners | Initials | owner.initials | As is |
| VF-24-02\_sample\_workbook.xlsx | Owners | Mobile | owner.mobile\_phone\_number | As is. Same initials and same mobile = same person |
| VF-24-02\_sample\_workbook.xlsx | Owners | Town | owner\_number.town | As is |
| VF-24-02\_sample\_workbook.xlsx | Owners | State | owner\_number.state\_code | As is |
| VF-24-02\_sample\_workbook.xlsx | Owners | ZIP | owner\_number.zip\_code | As text |
| VF-24-02\_sample\_workbook.xlsx | Owner changes | Subject no. | dog\_ownership.dog\_id | The dog behind the subject number |
| VF-24-02\_sample\_workbook.xlsx | Owner changes | From owner | dog\_ownership.owner\_id | On the row that ends |
| VF-24-02\_sample\_workbook.xlsx | Owner changes | To owner | dog\_ownership.owner\_id | On the row that starts |
| VF-24-02\_sample\_workbook.xlsx | Owner changes | Changed hands | dog\_ownership.owned\_until; dog\_ownership.owned\_from | End of one row and start of the next. The day itself goes to the new owner |
| VF-24-02\_sample\_workbook.xlsx | Owner changes | How we heard | dog\_ownership.ownership\_notice\_type\_id | Matched to ownership\_notice\_type |
| VF-24-02\_sample\_workbook.xlsx | Draws | Draw no. | draw.draw\_id | As is |
| VF-24-02\_sample\_workbook.xlsx | Draws | Subject no. | draw.subject\_id | As is |
| VF-24-02\_sample\_workbook.xlsx | Draws | Visit | draw.visit\_id | Enrolment = ENR, Month 3 = M03, Month 6 = M06, Month 12 = M12 |
| VF-24-02\_sample\_workbook.xlsx | Draws | Draw date | draw.drawn\_at | Date and time joined and read in the clinic time zone |
| VF-24-02\_sample\_workbook.xlsx | Draws | Draw time | draw.drawn\_at | Date and time joined and read in the clinic time zone |
| VF-24-02\_sample\_workbook.xlsx | Draws | Arrived | draw.arrived\_at | Read as Phoenix time |
| VF-24-02\_sample\_workbook.xlsx | Draws | Frozen | draw.frozen\_at | Read as Phoenix time |
| VF-24-02\_sample\_workbook.xlsx | Draws | SER vials | Not carried over | A count of rows in vial. It agrees for all 575 draws, so keeping it would only give it a chance to disagree |
| VF-24-02\_sample\_workbook.xlsx | Draws | EDT vials | Not carried over | A count of rows in vial. It agrees for all 575 draws |
| VF-24-02\_sample\_workbook.xlsx | Draws | Carrier | draw.carrier\_id | Matched to carrier |
| VF-24-02\_sample\_workbook.xlsx | Vials | Label | vial.label | As is. 275 labels appear twice; each row becomes its own vial |
| VF-24-02\_sample\_workbook.xlsx | Vials | Type | vial.sample\_type\_id; vial\_placement.sample\_type\_id | As is |
| VF-24-02\_sample\_workbook.xlsx | Vials | Draw no. | vial.draw\_id | As is. Blank for vials filled later, whose draw is found through source\_vial\_id |
| VF-24-02\_sample\_workbook.xlsx | Vials | Made from | vial.source\_vial\_id; vial.pool\_id | HV label: the vial that carried it at the Made time. PL number: pool\_id, on mixing tubes |
| VF-24-02\_sample\_workbook.xlsx | Vials | Made | vial.made\_at; vial\_placement.placed\_at | Read as Phoenix time. Start of the first storage position |
| VF-24-02\_sample\_workbook.xlsx | Vials | Filled µL | vial.filled\_volume\_ul; vial.source\_volume\_ul | As is. Also taken as the volume drawn from the source, for serum |
| VF-24-02\_sample\_workbook.xlsx | Vials | Left µL | Not carried over | Worked out: filled, less what was taken for other vials and pools; 0 once the vial has left. Agrees for every serum and DNA vial. For blood vials the drop in Left is what fills source\_volume\_ul on their DNA |
| VF-24-02\_sample\_workbook.xlsx | Vials | Box | vial\_placement.box\_id | The last position of the vial. Earlier ones come from the moves log |
| VF-24-02\_sample\_workbook.xlsx | Vials | Pos | vial\_placement.box\_position | The last position of the vial |
| VF-24-02\_sample\_workbook.xlsx | Vials | FT | Not carried over | A tally of bench thaws. Agrees with thaw\_log.csv for all 3,872 vials. It leaves out freezer failures and inherited thaws, so it is not the SOP-014 count |
| VF-24-02\_sample\_workbook.xlsx | Vials | Status | vial.departure\_type\_id | Shipped = S, Used up = U, Destroyed = D. On hand = empty |
| VF-24-02\_sample\_workbook.xlsx | Vials | Status date | vial.left\_on; vial\_placement.removed\_at | As is. The storage position is closed at the end of that day |
| VF-24-02\_sample\_workbook.xlsx | Vials | Note | vial.vial\_condition\_id; vial.shipment\_id | A remark is matched to vial\_condition. A shipment number is the same as in shipments.csv |
| VF-24-02\_sample\_workbook.xlsx | Pools | Pool no. | pool.pool\_id; pool\_ingredient.pool\_id | One row in pool, one row in pool\_ingredient for each vial |
| VF-24-02\_sample\_workbook.xlsx | Pools | Mixed | pool.mixed\_at | Read as Phoenix time |
| VF-24-02\_sample\_workbook.xlsx | Pools | From vial | pool\_ingredient.vial\_id | The vial that carried the label when the pool was mixed |
| VF-24-02\_sample\_workbook.xlsx | Pools | µL used | pool\_ingredient.volume\_ul | As is |
| VF-24-02\_sample\_workbook.xlsx | Pools | Mixed by | pool.mixed\_by\_staff\_member\_id; staff\_member.staff\_name | Matched to staff\_member |
| VF-24-02\_sample\_workbook.xlsx | Boxes | Box | box.box\_id; box\_placement.box\_id | As is |

… (48 more rows in the original file)

**Sheet: Tables**

| Table | Kind | What one row is | Rows from the March 31 data |
|---|---|---|---|
| clinic | Main | Veterinary clinics that enrol dogs and take draws. | 6 |
| dog | Main | One row for each real dog, however many subject numbers it has been given. | 171 |
| subject | Main | An enrolment of a dog at a clinic. A dog that enrols at a second clinic gets a second subject number. | 174 |
| owner | Main | One row for each real person who owns or has owned a study dog. Personal data: do not send outside Encanto and Palo Cristi. | 178 |
| owner\_number | Main | Owner numbers given out by the clinics. A person who enrols a dog at two clinics has two. | 181 |
| dog\_ownership | Main | Who owned a dog, and from when to when. Consent follows the person who owned the dog on the day of the draw. | 179 |
| consent\_form\_version | Main | The printed owner consent forms and what each one says. A new form is a new row. | 2 |
| signed\_consent | Main | Every consent form an owner has signed. Old forms are kept, because samples can stay under them. | 223 |
| consent\_withdrawal | Main | An owner's notice to stop. It reaches every sample taken from the dog, under any subject number, while that person owned it. | 11 |
| draw | Main | One visit by one dog to one clinic, with the tubes taken that day. | 575 |
| serology\_report | Main | Antibody results. A correction is a new report that points to the one it replaces; both are kept. | 1169 |
| vial | Main | One physical tube. Each tube has its own row for good, even when its label number is later put on another tube. | 3872 |
| pool | Main | A control serum mixed from several vials. | 11 |
| pool\_ingredient | Main | Each vial that went into a pool and how much was taken from it. The vial may itself hold serum from an earlier pool. | 112 |
| thaw | Main | Each time a vial was brought out and thawed on the bench. Freezer failures are not written here; they are worked out from freezer\_reading. | 659 |
| shipment | Main | A parcel of vials sent on one day to one place for one purpose. | 45 |
| freezer | Main | The freezers. | 4 |
| freezer\_reading | Main | Every temperature saved by the freezer monitor. | 18631 |
| box | Main | A storage box of 81 positions, 9 by 9, for one sample type. | 44 |
| box\_placement | Main | Which freezer a box was in, and from when to when. A move closes one row and opens the next. | 73 |
| vial\_placement | Main | Which box and position a vial was in, and from when to when. The freezer follows from box\_placement. | 3965 |
| staff\_member | Main | Encanto staff who thaw, mix and move samples. | 4 |
| breed | Lookup | Dog breeds, one spelling each. | 16 |
| carrier | Lookup | Who brings tubes from the clinics. | 3 |
| consent\_signing\_reason | Lookup | Why a consent form was signed. | 3 |
| departure\_type | Lookup | The ways a vial leaves stock. A vial with no departure is on hand. | 3 |
| dog\_match\_basis | Lookup | How we decided which dog a subject number belongs to. | 3 |
| laboratory | Lookup | Places we ship vials to. | 3 |
| move\_reason | Lookup | Why a box or a single vial was moved. | 8 |
| ownership\_notice\_type | Lookup | How we learned that a dog went to a new owner. | 3 |
| reading\_mode | Lookup | Why the freezer monitor saved a reading. | 2 |
| sample\_type | Lookup | What is in a vial, and what a box is for. | 4 |
| serology\_outcome | Lookup | Every result the laboratory can report, and the number to use when titers are compared. | 12 |
| serology\_test | Lookup | The antibody tests reported for each draw. | 2 |
| sex\_status | Lookup | Sex of the dog and whether it has been spayed or neutered. | 4 |
| shipment\_purpose | Lookup | What a shipment is for. | 3 |
| thaw\_reason | Lookup | Why a vial was brought out and thawed on the bench. | 6 |
| time\_zone | Lookup | The clocks used by the clinics and the receiving room. | 2 |
| vial\_condition | Lookup | Remarks the lab makes about a vial. | 5 |
| visit | Lookup | The planned study visits. | 4 |

**Sheet: Views and functions**

| Name | Kind | Column | Meaning |
|---|---|---|---|
| draw\_timing | View |   | How long each draw took to reach the freezer, with the clinic clock allowed for. Late means more than 8 hours (SOP-014, 1.5). |
| draw\_timing | View column | draw\_id | Draw number. |
| draw\_timing | View column | subject\_id | Subject number. |
| draw\_timing | View column | visit\_id | Visit. |
| draw\_timing | View column | drawn\_at\_clinic\_clock | Date and time as written on the tube card. |
| draw\_timing | View column | drawn\_on | Day of the draw at the clinic. |
| draw\_timing | View column | frozen\_at\_phoenix\_clock | Date and time frozen, by the receiving room clock. |
| draw\_timing | View column | hours\_to\_freezer | True hours from draw to freezer, not rounded. |
| draw\_timing | View column | is\_late | Yes if more than 8 hours. |
| freezer\_warm\_spell | View |   | Times when a freezer was warmer than -40 C, read from the monitor. A spell runs from the first warm reading to the next reading at -40 C or colder. Spells belong to one event until the freezer is back to -65 C, the alarm level. |
| freezer\_warm\_spell | View column | freezer\_id | The freezer. |
| freezer\_warm\_spell | View column | event\_started\_at | Start of the event this spell belongs to. |
| freezer\_warm\_spell | View column | spell\_started\_at | First reading warmer than -40 C. |
| freezer\_warm\_spell | View column | spell\_ended\_at | Next reading at -40 C or colder. |
| freezer\_warm\_spell | View column | warmest\_c | Warmest reading in the spell, in degrees Celsius. |
| monthly\_extract | View |   | The monthly file for Palo Cristi, layout 1.4 of 16 February 2026: the 20 fields, in order, for every vial the layout can take. Column names are in capitals because they are the file's field names. Vials the layout cannot take are in monthly\_extract\_companion. |
| monthly\_extract | View column | VIAL\_ID | Label on the tube. Where a label has been used twice, the newer vial is here and the older one is in the companion. |
| monthly\_extract | View column | SUBJECT\_ID | Subject number the draw was taken under. |
| monthly\_extract | View column | VISIT | ENR, M03, M06 or M12. |
| monthly\_extract | View column | SAMPLE\_TYPE | SER, EDT or DNA. |
| monthly\_extract | View column | PARENT\_ID | Label of the vial it was filled from. Empty if none, or if that vial is not in this file. |
| monthly\_extract | View column | DRAW\_DTTM | Draw date and time as on the tube card, by the clinic clock. |
| monthly\_extract | View column | FREEZE\_DTTM | Date and time the draw was frozen, by the Phoenix clock. Vials filled later carry the time of their draw. |
| monthly\_extract | View column | HOURS\_TO\_FREEZE | True hours from draw to freezer, one decimal. Allows for the clinic clock, so it can differ by an hour from the two times beside it. |
| monthly\_extract | View column | THAW\_CT | Thaw count under SOP-014. |
| monthly\_extract | View column | FILLED\_UL | Microliters filled. |
| monthly\_extract | View column | LEFT\_UL | Microliters left. 0 if the vial has left. |
| monthly\_extract | View column | FREEZER | Freezer. Empty if the vial has left. |
| monthly\_extract | View column | BOX | Box. For a vial that has left, the last one. |
| monthly\_extract | View column | POSITION | Position. For a vial that has left, the last one. |
| monthly\_extract | View column | STATUS | H on hand, S shipped, U used up, D destroyed. |
| monthly\_extract | View column | STATUS\_DT | Day the vial left. |
| monthly\_extract | View column | SHIPMENT\_NO | Shipment it left in. |
| monthly\_extract | View column | CONSENT\_VER | Form that governs the draw at the end of the period. |
| monthly\_extract | View column | CONSENT\_OK | Y if a form covers the draw and no withdrawal has stopped it, at the end of the period. Says nothing about genetic testing or other laboratories. |
| monthly\_extract | View column | WITHDRAWN\_DT | Day the clinic received the withdrawal. |
| monthly\_extract\_companion | View |   | Companion file sent beside the monthly extract: every vial layout 1.4 cannot take, with the reason, and every vial whose parent had to be left blank. Together the two files account for every vial. |
| monthly\_extract\_companion | View column | vial\_number | Permanent number of the tube (vial.vial\_id). |
| monthly\_extract\_companion | View column | label | Label on the tube. |
| monthly\_extract\_companion | View column | why\_listed | Why the vial, or its parent, is not in the main file. |
| monthly\_extract\_companion | View column | is\_in\_main\_file | Yes if the vial is in the main file and is listed here only for its parent. |
| monthly\_extract\_companion | View column | subject\_ids | Every subject number in the vial, with a space between. |
| monthly\_extract\_companion | View column | visit\_id | Visit. Empty for pooled serum. |
| monthly\_extract\_companion | View column | sample\_type\_id | SER, EDT, DNA or POOL. |
| monthly\_extract\_companion | View column | parent\_vial\_number | Permanent number of the tube it was filled from. |
| monthly\_extract\_companion | View column | parent\_label | Label of the tube it was filled from. |
| monthly\_extract\_companion | View column | filled\_from\_pool\_id | Pool it was filled from, if any. |
| monthly\_extract\_companion | View column | made\_at\_phoenix\_clock | When this vial was filled. |
| monthly\_extract\_companion | View column | drawn\_at\_clinic\_clock | Draw date and time on the tube card. Empty for pooled serum. |
| monthly\_extract\_companion | View column | frozen\_at\_phoenix\_clock | When the draw was frozen. Empty for pooled serum. |
| monthly\_extract\_companion | View column | hours\_to\_freezer | True hours from draw to freezer. Empty for pooled serum. |
| monthly\_extract\_companion | View column | thaw\_count | Thaw count under SOP-014. |
| monthly\_extract\_companion | View column | filled\_volume\_ul | Microliters filled. |
| monthly\_extract\_companion | View column | volume\_left\_ul | Microliters left. 0 if the vial has left. |
| monthly\_extract\_companion | View column | freezer\_id | Freezer. Empty if the vial has left. |
| monthly\_extract\_companion | View column | box\_id | Box, or the last one. |
| monthly\_extract\_companion | View column | box\_position | Position, or the last one. |
| monthly\_extract\_companion | View column | status\_id | H on hand, S shipped, U used up, D destroyed. |
| monthly\_extract\_companion | View column | status\_on | Day the vial left. |

… (41 more rows in the original file)

**Sheet: Lookup values**

| Lookup table | Key | Values |
|---|---|---|
| breed | 1 | breed\_name: Australian Shepherd |
| breed | 2 | breed\_name: Beagle |
| breed | 3 | breed\_name: Blue Heeler |
| breed | 4 | breed\_name: Border Collie |
| breed | 5 | breed\_name: Boxer |
| breed | 6 | breed\_name: Chihuahua |
| breed | 7 | breed\_name: Dachshund |
| breed | 8 | breed\_name: Doberman |
| breed | 9 | breed\_name: German Shepherd |
| breed | 10 | breed\_name: Golden Retriever |
| breed | 11 | breed\_name: Great Dane |
| breed | 12 | breed\_name: Husky |
| breed | 13 | breed\_name: Labrador Retriever |
| breed | 14 | breed\_name: Mixed |
| breed | 15 | breed\_name: Pit Bull Terrier |
| breed | 16 | breed\_name: Pointer |
| carrier | 1 | carrier\_name: Encanto van |
| carrier | 2 | carrier\_name: Sun Route Courier |
| carrier | 3 | carrier\_name: High Desert Delivery |
| consent\_signing\_reason | ENROLMENT | description: Signed when the subject number was enrolled |
| consent\_signing\_reason | NEW\_OWNER | description: Signed by a new owner |
| consent\_signing\_reason | RE\_SIGNED | description: Same owner re-signed on a new form |
| departure\_type | D | departure\_type\_name: Destroyed |
| departure\_type | S | departure\_type\_name: Shipped |
| departure\_type | U | departure\_type\_name: Used up |
| dog\_match\_basis | DETAILS | description: Same name, breed, birth date, sex and owner phone as an earlier subject number; microchip still to be read again |
| dog\_match\_basis | FIRST | description: First subject number given to this dog |
| dog\_match\_basis | MICROCHIP | description: Same full microchip number as an earlier subject number |
| laboratory | 1 | laboratory\_name: Palo Cristi Animal Health; is\_other\_laboratory: no |
| laboratory | 2 | laboratory\_name: Rincon Genomics; is\_other\_laboratory: yes |
| laboratory | 3 | laboratory\_name: Dos Cabezas Assay Works; is\_other\_laboratory: yes |
| move\_reason | BOX\_FULL | description: Box full |
| move\_reason | CONSOLIDATE | description: Consolidating |
| move\_reason | DEFROST | description: Defrost |
| move\_reason | FREEZER\_ALARM | description: Freezer alarm |
| move\_reason | FREEZER\_REPAIRED | description: Freezer repaired |
| move\_reason | SORT | description: Sorting by type |
| move\_reason | SPACE | description: Space |
| move\_reason | WRONG\_BOX | description: Returned to wrong box, refiled |
| ownership\_notice\_type | CLINIC\_PHONE | description: Clinic phoned |
| ownership\_notice\_type | OWNER\_EMAIL | description: Old owner emailed clinic |
| ownership\_notice\_type | VISIT | description: New owner at visit |
| reading\_mode | alarm | description: Saved every two minutes while the probe is in alarm |
| reading\_mode | routine | description: Saved every four hours |
| sample\_type | DNA | sample\_type\_name: Extracted DNA |
| sample\_type | EDT | sample\_type\_name: Whole blood in EDTA |
| sample\_type | POOL | sample\_type\_name: Mixing tube for a pooled serum (never stored) |
| sample\_type | SER | sample\_type\_name: Serum |
| serology\_outcome | 1 | serology\_test\_id: IgG; outcome\_as\_reported: &lt;1:2; titer\_reading: 1; description: Below the lowest dilution tested; read as 1:1 |
| serology\_outcome | 2 | serology\_test\_id: IgG; outcome\_as\_reported: 1:2; titer\_reading: 2; description: Titer 1:2 |
| serology\_outcome | 3 | serology\_test\_id: IgG; outcome\_as\_reported: 1:4; titer\_reading: 4; description: Titer 1:4 |
| serology\_outcome | 4 | serology\_test\_id: IgG; outcome\_as\_reported: 1:8; titer\_reading: 8; description: Titer 1:8 |
| serology\_outcome | 5 | serology\_test\_id: IgG; outcome\_as\_reported: 1:16; titer\_reading: 16; description: Titer 1:16 |
| serology\_outcome | 6 | serology\_test\_id: IgG; outcome\_as\_reported: 1:32; titer\_reading: 32; description: Titer 1:32 |
| serology\_outcome | 7 | serology\_test\_id: IgG; outcome\_as\_reported: 1:64; titer\_reading: 64; description: Titer 1:64 |
| serology\_outcome | 8 | serology\_test\_id: IgG; outcome\_as\_reported: 1:128; titer\_reading: 128; description: Titer 1:128 |
| serology\_outcome | 9 | serology\_test\_id: IgG; outcome\_as\_reported: &gt;=1:256; titer\_reading: 256; description: At or above the highest dilution tested; read as 1:256 |
| serology\_outcome | 10 | serology\_test\_id: IgG; outcome\_as\_reported: AC; titer\_reading: empty; description: No titer could be read. Taken to mean anticomplementary; to be confirmed |
| serology\_outcome | 11 | serology\_test\_id: IgM; outcome\_as\_reported: Pos; titer\_reading: empty; description: Positive |

… (27 more rows in the original file)

## vf2402\_model.pdf

[Open the file](output/vf2402_model.pdf) · PDF, 520 KB

```
--- page 1 of 6 ---
VF-24-02 sample database: overview
The 21 main tables and how they join. The 19 lookup tables are left out here and shown on the pages that follow. Read each line from the crow's foot: a thaw is "of" a vial.
zero, one or many
zero or one
exactly one
PK primary key.  FK foreign key.  Every line leads to the other table's primary key, wherever it touches.  Grey: lookup, or on another page.
Schema vf2402. Page 1 of 6
Clinics, dogs and owners
Owner consent
Draws and serology
Vials, pools, thaws and shipments
Boxes and freezers
clinic
PK  clinic_id
a clinic in the study
dog
PK  dog_id
one real dog
subject
PK  subject_id
an enrolment number
  enrolled at  
  is the dog  
owner
PK  owner_id
one real person
owner_number
PK  owner_number_id
number given by a clinic
  given to  
dog_ownership
PK  dog_ownership_id
who owned it, and when
  of  
  by  
signed_consent
PK  signed_consent_id
a form the owner signed
  written for  
  names  
  signed under  
consent_form_version
PK  consent_form_version_id
what form 1.2 or 2.0 says
  on form  
consent_withdrawal
PK  consent_withdrawal_id
owner told us to stop
  entered for  
  ends consent of  
draw
PK  draw_id
one visit, one set of tubes
  taken from  
serology_report
PK  serology_report_id
IgG or IgM result
  tests  
vial
PK  vial_id
one physical tube, for good
  filled at receiving from  
pool
PK  pool_id
serum mixed from several
  is mixing tube of  
shipment
PK  shipment_id
a parcel of vials
  left in  
pool_ingredient
PK  pool_ingredient_id
a vial and how much of it
  taken from  
  went into  
thaw
PK  thaw_id
one thaw on the bench
  of  
  done for  
box
PK  box_id
81 positions
vial_placement
PK  vial_placement_id
box and position, from, to
  of  
  in  
box_placement
PK  box_placement_id
freezer, from, to
  of  
freezer
PK  freezer_id
F-01 to F-04
  in  
freezer_reading
PK  freezer_reading_id
the monitor file
  of  
corrects
filled from

--- page 2 of 6 ---
Clinics, dogs and owners
One dog can hold several subject numbers, one person several owner numbers, and a dog can change owners. Consent hangs on dog_ownership.
zero, one or many
zero or one
exactly one
PK primary key.  FK foreign key.  Every line leads to the other table's primary key, wherever it touches.  Grey: lookup, or on another page.
Schema vf2402. Page 2 of 6
clinic
PK clinic_id
text
 
clinic_name
text
 
street_address
text
 
town
text
 
state_code
text
 
zip_code
text
 
phone_number text
 
signed_up_on
date
FK time_zone_id
text
time_zone
PK time_zone_id text
description
text
dog
PK dog_id
integer
 
dog_name
text
FK breed_id
integer
FK sex_status_id
text
 
birth_date
date
 
microchip_number text (may be empty)
breed
PK breed_id
integer
breed_name text
sex_status
PK sex_status_id
text
sex_status_name text
subject
PK subject_id
text
FK dog_id
integer
FK dog_match_basis_id
text
FK clinic_id
text
enrolled_on
date
enrolment_weight_kg
numeric(5,1)
microchip_as_recorded text (may be empty)
dog_match_basis
PK dog_match_basis_id text
 
description
text
owner
PK owner_id
integer
 
initials
text
 
mobile_phone_number text
owner_number
PK owner_number_id text
FK owner_id
integer
town
text
state_code
text
zip_code
text
dog_ownership
PK dog_ownership_id
integer
FK dog_id
integer
FK owner_id
integer
owned_from
date (may be empty)
owned_until
date (may be empty)
FK ownership_notice_type_id text (may be empty)
ownership_notice_type
PK ownership_notice_type_id text
 
description
text

--- page 3 of 6 ---
Owner consent
Every form is kept. A form or withdrawal belongs to one ownership of one dog, so it reaches that owner's samples under every subject number and nobody else's.
zero, one or many
zero or one
exactly one
PK primary key.  FK foreign key.  Every line leads to the other table's primary key, wherever it touches.  Grey: lookup, or on another page.
Schema vf2402. Page 3 of 6
signed_consent
PK signed_consent_id
integer
tracker_row_number
integer (may be empty)
FK subject_id
text
FK dog_id
integer
FK dog_ownership_id
integer
FK owner_number_id
text
FK consent_form_version_id
text
FK consent_signing_reason_id text
signed_on
date
allows_genetic_testing
boolean (may be empty)
allows_other_laboratories
boolean (may be empty)
allows_keeping_after_study boolean (may be empty)
covers_earlier_samples
boolean (may be empty)
FK has_tick_boxes
boolean
consent_form_version
PK consent_form_version_id
text
 
in_use_from
date
 
in_use_to
date (may be empty)
 
has_tick_boxes
boolean
 
withdrawal_stops_pooled_serum boolean
consent_signing_reason
PK consent_signing_reason_id text
 
description
text
subject
PK  subject_id
dog_ownership
PK  dog_ownership_id
owner_number
PK  owner_number_id
consent_withdrawal
PK consent_withdrawal_id integer
FK subject_id
text
FK dog_id
integer
FK dog_ownership_id
integer
notice_received_on
date
entered_on
date

--- page 4 of 6 ---
Draws and serology
A correction is a new report that points to the one it replaces.
zero, one or many
zero or one
exactly one
PK primary key.  FK foreign key.  Every line leads to the other table's primary key, wherever it touches.  Grey: lookup, or on another page.
Schema vf2402. Page 4 of 6
draw
PK draw_id
text
FK subject_id text
FK visit_id
text
 
drawn_at
timestamptz
 
arrived_at timestamptz
 
frozen_at
timestamptz
FK carrier_id
integer
visit
PK visit_id
text
visit_name
text
months_after_enrolment integer
carrier
PK carrier_id
integer
carrier_name text
subject
PK  subject_id
serology_report
PK serology_report_id
text
FK draw_id
text
FK serology_test_id
text
FK serology_outcome_id
integer
 
reported_on
date
FK replaced_serology_report_id text (may be empty)
serology_outcome
PK serology_outcome_id integer
FK serology_test_id
text
 
outcome_as_reported text
 
titer_reading
integer (may be empty)
 
description
text
serology_test
PK serology_test_id text
description
text
replaced_serology_report_id

--- page 5 of 6 ---
Vials, pools, thaws and shipments
A vial comes from exactly one of: a draw, another vial, or a pool (mixing tube). vial_id is permanent; the label is not. shipment_id is joined with left_on, and pool_id with made_at, so the dates must agree.
zero, one or many
zero or one
exactly one
PK primary key.  FK foreign key.  Every line leads to the other table's primary key, wherever it touches.  Grey: lookup, or on another page.
Schema vf2402. Page 5 of 6
vial
PK vial_id
integer
label
text
FK sample_type_id
text
FK draw_id
text (may be empty)
FK source_vial_id
integer (may be empty)
FK pool_id
text (may be empty)
FK made_at
timestamptz
filled_volume_ul
integer
source_volume_ul
integer (may be empty)
FK vial_condition_id
text (may be empty)
FK departure_type_id
text (may be empty)
FK left_on
date (may be empty)
FK shipment_id
text (may be empty)
shipment_line_number integer (may be empty)
shipped_volume_ul
integer (may be empty)
pool
PK pool_id
text
 
mixed_at
timestamptz
FK mixed_by_staff_member_id integer
shipment
PK shipment_id
text
 
shipped_on
date
FK laboratory_id
integer
FK shipment_purpose_id text
sample_type
PK sample_type_id
text
 
sample_type_name text
vial_condition
PK vial_condition_id text
 
description
text
departure_type
PK departure_type_id
text
 
departure_type_name text
draw
PK  draw_id
staff_member
PK staff_member_id integer
staff_name
text
pool_ingredient
PK pool_ingredient_id integer
FK pool_id
text
FK vial_id
integer
 
volume_ul
integer
thaw
PK thaw_id
integer
 
log_entry_number integer (may be empty)
FK vial_id
integer
 
thawed_at
timestamptz
FK thaw_reason_id
text
FK pool_id
text (may be empty)
FK staff_member_id
integer
thaw_reason
PK thaw_reason_id text
description
text
laboratory
PK laboratory_id
integer
laboratory_name
text
is_other_laboratory boolean
shipment_purpose
PK shipment_purpose_id text
description
text
is_genetic_testing
boolean
source_vial_id

--- page 6 of 6 ---
Boxes and freezers
Where a vial was at any moment is vial_placement joined to box_placement. The freezer is never written on the vial. sample_type_id is part of both joins from vial_placement, so a vial cannot go into the wrong kind of box.
zero, one or many
zero or one
exactly one
PK primary key.  FK foreign key.  Every line leads to the other table's primary key, wherever it touches.  Grey: lookup, or on another page.
Schema vf2402. Page 6 of 6
box
PK box_id
text
FK sample_type_id text
 
opened_on
date
sample_type
PK  sample_type_id
vial_placement
PK vial_placement_id
integer
FK vial_id
integer
FK box_id
text
FK sample_type_id
text
 
box_position
text
 
placed_at
timestamptz
 
removed_at
timestamptz (may be empty)
 
log_entry_number
integer (may be empty)
FK move_reason_id
text (may be empty)
FK moved_by_staff_member_id integer (may be empty)
move_reason
PK move_reason_id text
 
description
text
vial
PK  vial_id
staff_member
PK  staff_member_id
box_placement
PK box_placement_id
integer
FK box_id
text
FK freezer_id
text
 
placed_at
timestamptz
 
removed_at
timestamptz (may be empty)
 
log_entry_number
integer (may be empty)
FK move_reason_id
text (may be empty)
FK moved_by_staff_member_id integer (may be empty)
freezer
PK freezer_id
text
 
set_temperature_c numeric(4,1)
freezer_reading
PK freezer_reading_id bigint
FK freezer_id
text
 
read_at
timestamptz
 
temperature_c
numeric(4,1)
FK reading_mode_id
text
reading_mode
PK reading_mode_id text
 
description
text
```

## vf2402\_queries.sql

[Open the file](output/vf2402_queries.sql) · SQL code, 8 KB

```
-- ============================================================================
-- VF-24-02 sample database: the eight questions
-- Written against schema vf2402 (vf2402_schema.sql). Read only.
--
-- Run:  psql -X -v ON_ERROR_STOP=1 -d <database> -f vf2402_queries.sql
--
-- To ask again for another date, freezer or pool, change the settings here.
-- In a tool other than psql, replace :'as_of' and the others by hand.
-- A date means close of business that day in Phoenix.
-- ============================================================================
\set ON_ERROR_STOP on
\set as_of          '2026-03-31'
\set freezer        'F-03'
\set event_evening  '2026-01-13'
\set receiving_lab  'Rincon Genomics'
\set pool           'PL-07'
\set first_visit    'ENR'
\set later_visit    'M06'

SET search_path = vf2402, public;


\echo
\echo '1. How many different dogs are in the study? Which subject numbers belong to the same dog?'
SELECT count(DISTINCT s.dog_id) AS different_dogs,
       count(*)                 AS subject_numbers,
       (SELECT string_agg(same_dog, ';  ' ORDER BY same_dog)
        FROM (SELECT string_agg(s2.subject_id, ' = ' ORDER BY s2.enrolled_on) || ' (' || d.dog_name || ')' AS same_dog
              FROM subject s2 JOIN dog d USING (dog_id)
              WHERE s2.enrolled_on <= :'as_of'
              GROUP BY d.dog_id, d.dog_name HAVING count(*) > 1) x) AS same_dog
FROM subject s
WHERE s.enrolled_on <= :'as_of';


\echo
\echo '2. Which draws took more than 8 hours to get from the dog to the freezer?'
SELECT count(*) OVER ()                     AS late_draws,
       t.draw_id, t.subject_id,
       t.drawn_at_clinic_clock, t.frozen_at_phoenix_clock,
       round(t.hours_to_freezer, 2)         AS hours_to_freezer
FROM draw_timing t
WHERE t.is_late
  AND t.frozen_at_phoenix_clock::date <= :'as_of'
ORDER BY t.draw_id;


\echo
\echo '3. On the evening the freezer failed, how many vials have to be counted as thawed under SOP-014?'
SELECT e.freezer_id,
       e.event_started_at AT TIME ZONE 'America/Phoenix' AS warm_from_phoenix_clock,
       count(*) FILTER (WHERE e.warm_minutes > 30)       AS vials_counted_as_thawed,
       count(*) FILTER (WHERE e.warm_minutes <= 30)      AS vials_moved_out_in_time
FROM vial_warm_exposure e
WHERE e.freezer_id = :'freezer'
  AND (e.event_started_at AT TIME ZONE 'America/Phoenix')::date = :'event_evening'
GROUP BY e.freezer_id, e.event_started_at
ORDER BY e.event_started_at;


\echo
\echo '4. Of the vials on hand, how many stand at no thaws, one, two, three, and four or more?'
SELECT b.thaws, count(t.vial_id) AS vials_on_hand
FROM (VALUES (0, '0'), (1, '1'), (2, '2'), (3, '3'), (4, '4 or more')) AS b (bucket, thaws)
LEFT JOIN (SELECT c.vial_id, least(c.thaw_count, 4) AS bucket
           FROM vial_thaw_count_at(:'as_of') c
           JOIN vial_status_at(:'as_of') s USING (vial_id)
           WHERE s.status_id = 'H') t USING (bucket)
GROUP BY b.bucket, b.thaws
ORDER BY b.bucket;


\echo
\echo '5. Of the vials on hand, how many could go to the laboratory for genetic testing under the consent as it stands?'
SELECT coalesce(st.sample_type_name, 'Total') AS sample_type,
       count(*)                               AS vials_on_hand,
       count(*) FILTER (WHERE c.is_covered AND NOT c.is_stopped
                          AND c.allows_genetic_testing
                          AND (c.allows_other_laboratories OR NOT l.is_other_laboratory)) AS vials_that_could_go
FROM vial_status_at(:'as_of') s
JOIN vial v USING (vial_id)
JOIN sample_type st USING (sample_type_id)
JOIN vial_consent_at(:'as_of') c USING (vial_id)
JOIN laboratory l ON l.laboratory_name = :'receiving_lab'
WHERE s.status_id = 'H'
GROUP BY ROLLUP (st.sample_type_name)
ORDER BY st.sample_type_name NULLS LAST;


\echo
\echo '6. Which vials have we shipped that the consent did not allow on the day they shipped?'
WITH shipped_sample AS (
    -- one row for each draw in each shipped vial, with the consent in force on the ship date
    SELECT sh.shipment_id, sh.shipped_on, v.shipment_line_number, v.label, d.subject_id,
           p.is_genetic_testing, l.is_other_laboratory, c.*
    FROM (SELECT DISTINCT shipped_on FROM shipment WHERE shipped_on <= :'as_of') ship_day
    CROSS JOIN LATERAL vial_draw_consent_at(ship_day.shipped_on) c
    JOIN shipment sh ON sh.shipped_on = ship_day.shipped_on
    JOIN vial v ON v.shipment_id = sh.shipment_id AND v.vial_id = c.vial_id
    JOIN draw d ON d.draw_id = c.draw_id
    JOIN laboratory l USING (laboratory_id)
    JOIN shipment_purpose p USING (shipment_purpose_id)
), problem AS (
    SELECT s.*, r.reason_order, r.reason
    FROM shipped_sample s
    CROSS JOIN LATERAL (VALUES
        (1, CASE WHEN s.is_stopped THEN 'owner withdrew, notice received ' || s.withdrawal_received_on END),
        (2, CASE WHEN s.signed_consent_id IS NULL THEN 'no consent form covers the sample' END),
        (3, CASE WHEN s.is_genetic_testing AND NOT s.allows_genetic_testing THEN 'form ' || s.consent_form_version_id || ' does not allow genetic testing' END),
        (4, CASE WHEN s.is_other_laboratory AND NOT s.allows_other_laboratories THEN 'form ' || s.consent_form_version_id || ' does not allow other laboratories' END)
    ) AS r (reason_order, reason)
    WHERE r.reason IS NOT NULL
), by_reason AS (
    SELECT shipment_id, shipped_on, shipment_line_number, vial_id, label, reason_order, reason,
           string_agg(DISTINCT subject_id, ', ' ORDER BY subject_id) AS subject_ids,
           min(CASE WHEN reason_order = 1 THEN CASE WHEN withdrawal_entered_on < shipped_on THEN 'Yes, entered ' || withdrawal_entered_on
                                                    WHEN withdrawal_entered_on = shipped_on THEN 'Entered the same day'
                                                    ELSE 'No, entered ' || withdrawal_entered_on END END) AS in_tracker
    FROM problem
    GROUP BY shipment_id, shipped_on, shipment_line_number, vial_id, label, reason_order, reason
)
SELECT shipment_id, shipped_on, label,
       string_agg(subject_ids || ': ' || reason, '; ' ORDER BY reason_order, reason) AS reason,
       coalesce(max(in_tracker), 'Not a withdrawal')                                 AS withdrawal_in_tracker_on_ship_date
FROM by_reason
GROUP BY shipment_id, shipped_on, shipment_line_number, vial_id, label
ORDER BY shipment_id, shipment_line_number;


\echo
\echo '7. Which dogs are in the pool, and how many microliters of it came from each dog?'
SELECT d.dog_name, string_agg(DISTINCT t.subject_id, ', ') AS subject_id,
       round(sum(vs.share * m.mixed_volume_ul), 1)         AS microliters,
       round(100 * sum(vs.share), 1)                       AS percent_of_pool
FROM vial tube
JOIN (SELECT pool_id, sum(volume_ul) AS mixed_volume_ul FROM pool_ingredient GROUP BY pool_id) m USING (pool_id)
JOIN vial_share vs ON vs.vial_id = tube.vial_id
JOIN draw t ON t.draw_id = vs.draw_id
JOIN subject s USING (subject_id)
JOIN dog d USING (dog_id)
WHERE tube.pool_id = :'pool'
GROUP BY d.dog_id, d.dog_name
ORDER BY microliters DESC, subject_id;


\echo
\echo '8. For how many subject numbers was the later IgG titer a quarter of the first one or less?'
SELECT count(*) FILTER (WHERE later.titer_reading * 4 <= first.titer_reading) AS fell_to_a_quarter_or_less,
       count(*) FILTER (WHERE later.titer_reading IS NOT NULL AND first.titer_reading IS NOT NULL) AS subject_numbers_compared,
       count(*) FILTER (WHERE later.titer_reading IS NULL OR first.titer_reading IS NULL) AS not_compared_no_titer_read
FROM draw d1
JOIN draw d2 USING (subject_id)
JOIN serology_result_at(:'as_of') first ON first.draw_id = d1.draw_id AND first.serology_test_id = 'IgG'
JOIN serology_result_at(:'as_of') later ON later.draw_id = d2.draw_id AND later.serology_test_id = 'IgG'
WHERE d1.visit_id = :'first_visit'
  AND d2.visit_id = :'later_visit';
```

## vf2402\_schema.sql

[Open the file](output/vf2402_schema.sql) · SQL code, 91 KB

```
-- ============================================================================
-- VF-24-02 sample database: data model
-- Encanto Veterinary Biorepository, written to DB-STD-03 version 3
--
-- Run once on an empty PostgreSQL 16 database:
--   psql -X -v ON_ERROR_STOP=1 -d <database> -f vf2402_schema.sql
--
-- Creates schema vf2402: tables, constraints, lookup rows, indexes, triggers,
-- functions, views and comments. No study data is loaded by this script.
--
-- Time: every moment is stored as timestamptz. "Phoenix" below means the wall
-- clock in the receiving room (America/Phoenix, no daylight saving).
-- "As of" a date means close of business that day in Phoenix, taken as midnight.
-- ============================================================================
\set ON_ERROR_STOP on

BEGIN;

CREATE EXTENSION IF NOT EXISTS btree_gist;

CREATE SCHEMA vf2402;
COMMENT ON SCHEMA vf2402 IS 'Study VF-24-02, canine Valley fever: dogs, owner consent, draws, vials, storage, shipments and serology.';

SET LOCAL search_path = vf2402, public;


-- ############################################################################
-- 1. LOOKUP TABLES
-- ############################################################################

CREATE TABLE time_zone (
    time_zone_id    text NOT NULL,
    description     text NOT NULL,
    CONSTRAINT time_zone_pk PRIMARY KEY (time_zone_id)
);
COMMENT ON TABLE  time_zone IS 'The clocks used by the clinics and the receiving room.';
COMMENT ON COLUMN time_zone.time_zone_id IS 'Standard name of the time zone as PostgreSQL knows it. Comes from outside (IANA list).';
COMMENT ON COLUMN time_zone.description IS 'What the zone means in practice, including whether it changes for daylight saving.';
INSERT INTO time_zone VALUES
    ('America/Phoenix', 'Arizona time. No daylight saving.'),
    ('America/Denver',  'Mountain time with daylight saving: New Mexico and the Navajo Nation.');

CREATE TABLE breed (
    breed_id    integer GENERATED ALWAYS AS IDENTITY,
    breed_name  text NOT NULL,
    CONSTRAINT breed_pk PRIMARY KEY (breed_id),
    CONSTRAINT breed_name_uq UNIQUE (breed_name)
);
COMMENT ON TABLE  breed IS 'Dog breeds, one spelling each.';
COMMENT ON COLUMN breed.breed_id IS 'Breed number. Generated.';
COMMENT ON COLUMN breed.breed_name IS 'Full breed name. Short forms in the workbook (Lab, Pit Bull, Ger. Shepherd, Golden Ret.) are loaded under the full name.';
INSERT INTO breed (breed_name) VALUES
    ('Australian Shepherd'), ('Beagle'), ('Blue Heeler'), ('Border Collie'), ('Boxer'), ('Chihuahua'),
    ('Dachshund'), ('Doberman'), ('German Shepherd'), ('Golden Retriever'), ('Great Dane'), ('Husky'),
    ('Labrador Retriever'), ('Mixed'), ('Pit Bull Terrier'), ('Pointer');

CREATE TABLE sex_status (
    sex_status_id    text NOT NULL,
    sex_status_name  text NOT NULL,
    CONSTRAINT sex_status_pk PRIMARY KEY (sex_status_id),
    CONSTRAINT sex_status_name_uq UNIQUE (sex_status_name)
);
COMMENT ON TABLE  sex_status IS 'Sex of the dog and whether it has been spayed or neutered.';
COMMENT ON COLUMN sex_status.sex_status_id IS 'Short code. Set in this script.';
COMMENT ON COLUMN sex_status.sex_status_name IS 'The code in words.';
INSERT INTO sex_status VALUES
    ('F', 'Female'), ('FS', 'Female, spayed'), ('M', 'Male'), ('MN', 'Male, neutered');

CREATE TABLE dog_match_basis (
    dog_match_basis_id  text NOT NULL,
    description         text NOT NULL,
    CONSTRAINT dog_match_basis_pk PRIMARY KEY (dog_match_basis_id)
);
COMMENT ON TABLE  dog_match_basis IS 'How we decided which dog a subject number belongs to.';
COMMENT ON COLUMN dog_match_basis.dog_match_basis_id IS 'Short code. Set in this script.';
COMMENT ON COLUMN dog_match_basis.description IS 'What the code means.';
INSERT INTO dog_match_basis VALUES
    ('FIRST',     'First subject number given to this dog'),
    ('MICROCHIP', 'Same full microchip number as an earlier subject number'),
    ('DETAILS',   'Same name, breed, birth date, sex and owner phone as an earlier subject number; microchip still to be read again');

CREATE TABLE ownership_notice_type (
    ownership_notice_type_id  text NOT NULL,
    description               text NOT NULL,
    CONSTRAINT ownership_notice_type_pk PRIMARY KEY (ownership_notice_type_id)
);
COMMENT ON TABLE  ownership_notice_type IS 'How we learned that a dog went to a new owner.';
COMMENT ON COLUMN ownership_notice_type.ownership_notice_type_id IS 'Short code. Set in this script.';
COMMENT ON COLUMN ownership_notice_type.description IS 'The wording used in the workbook.';
INSERT INTO ownership_notice_type VALUES
    ('VISIT', 'New owner at visit'), ('CLINIC_PHONE', 'Clinic phoned'), ('OWNER_EMAIL', 'Old owner emailed clinic');

CREATE TABLE consent_form_version (
    consent_form_version_id       text NOT NULL,
    in_use_from                   date NOT NULL,
    in_use_to                     date,
    has_tick_boxes                boolean NOT NULL,
    withdrawal_stops_pooled_serum boolean NOT NULL,
    CONSTRAINT consent_form_version_pk PRIMARY KEY (consent_form_version_id),
    CONSTRAINT consent_form_version_ticks_uq UNIQUE (consent_form_version_id, has_tick_boxes),
    CONSTRAINT consent_form_version_dates_ck CHECK (in_use_to >= in_use_from)
);
COMMENT ON TABLE  consent_form_version IS 'The printed owner consent forms and what each one says. A new form is a new row.';
COMMENT ON COLUMN consent_form_version.consent_form_version_id IS 'Version printed on the form. Comes from outside (Palo Cristi).';
COMMENT ON COLUMN consent_form_version.in_use_from IS 'First day the form was in use.';
COMMENT ON COLUMN consent_form_version.in_use_to IS 'Last day the form was in use. Empty while it is the current form.';
COMMENT ON COLUMN consent_form_version.has_tick_boxes IS 'Yes if the owner ticks the extra uses. No for form 1.2, which forbids genetic testing and other laboratories outright.';
COMMENT ON COLUMN consent_form_version.withdrawal_stops_pooled_serum IS 'Yes if a withdrawal also stops serum already mixed with other dogs (form 1.2, item 8). No if serum mixed before the notice stays in use (form 2.0, item 7).';
INSERT INTO consent_form_version VALUES
    ('1.2', '2024-03-04', '2025-01-12', false, true),
    ('2.0', '2025-01-13', NULL,         true,  false);

CREATE TABLE consent_signing_reason (
    consent_signing_reason_id  text NOT NULL,
    description                text NOT NULL,
    CONSTRAINT consent_signing_reason_pk PRIMARY KEY (consent_signing_reason_id)
);
COMMENT ON TABLE  consent_signing_reason IS 'Why a consent form was signed.';
COMMENT ON COLUMN consent_signing_reason.consent_signing_reason_id IS 'Short code. Set in this script.';
COMMENT ON COLUMN consent_signing_reason.description IS 'What the code means.';
INSERT INTO consent_signing_reason VALUES
    ('ENROLMENT', 'Signed when the subject number was enrolled'),
    ('RE_SIGNED', 'Same owner re-signed on a new form'),
    ('NEW_OWNER', 'Signed by a new owner');

CREATE TABLE visit (
    visit_id                text NOT NULL,
    visit_name              text NOT NULL,
    months_after_enrolment  integer NOT NULL,
    CONSTRAINT visit_pk PRIMARY KEY (visit_id),
    CONSTRAINT visit_name_uq UNIQUE (visit_name),
    CONSTRAINT visit_months_uq UNIQUE (months_after_enrolment)
);
COMMENT ON TABLE  visit IS 'The planned study visits.';
COMMENT ON COLUMN visit.visit_id IS 'Visit code used in the monthly extract. Comes from outside (Palo Cristi layout 1.4).';
COMMENT ON COLUMN visit.visit_name IS 'Visit name used in the workbook.';
COMMENT ON COLUMN visit.months_after_enrolment IS 'Months after enrolment when the visit is due.';
INSERT INTO visit VALUES ('ENR', 'Enrolment', 0), ('M03', 'Month 3', 3), ('M06', 'Month 6', 6), ('M12', 'Month 12', 12);

CREATE TABLE carrier (
    carrier_id    integer GENERATED ALWAYS AS IDENTITY,
    carrier_name  text NOT NULL,
    CONSTRAINT carrier_pk PRIMARY KEY (carrier_id),
    CONSTRAINT carrier_name_uq UNIQUE (carrier_name)
);
COMMENT ON TABLE  carrier IS 'Who brings tubes from the clinics.';
COMMENT ON COLUMN carrier.carrier_id IS 'Carrier number. Generated.';
COMMENT ON COLUMN carrier.carrier_name IS 'Name of the carrier.';
INSERT INTO carrier (carrier_name) VALUES ('Encanto van'), ('Sun Route Courier'), ('High Desert Delivery');

CREATE TABLE sample_type (
    sample_type_id    text NOT NULL,
    sample_type_name  text NOT NULL,
    CONSTRAINT sample_type_pk PRIMARY KEY (sample_type_id),
    CONSTRAINT sample_type_name_uq UNIQUE (sample_type_name)
);
COMMENT ON TABLE  sample_type IS 'What is in a vial, and what a box is for.';
COMMENT ON COLUMN sample_type.sample_type_id IS 'Code used in the workbook and the extract. Comes from outside.';
COMMENT ON COLUMN sample_type.sample_type_name IS 'The code in words.';
INSERT INTO sample_type VALUES
    ('SER', 'Serum'), ('EDT', 'Whole blood in EDTA'), ('DNA', 'Extracted DNA'),
    ('POOL', 'Mixing tube for a pooled serum (never stored)');

CREATE TABLE vial_condition (
    vial_condition_id  text NOT NULL,
    description        text NOT NULL,
    CONSTRAINT vial_condition_pk PRIMARY KEY (vial_condition_id)
);
COMMENT ON TABLE  vial_condition IS 'Remarks the lab makes about a vial.';
COMMENT ON COLUMN vial_condition.vial_condition_id IS 'Short code. Set in this script.';
COMMENT ON COLUMN vial_condition.description IS 'The remark as written in the workbook.';
INSERT INTO vial_condition VALUES
    ('CAP_REPLACED', 'cap replaced'), ('HEMOLYZED', 'slightly hemolyzed'), ('LABEL_SMUDGED', 'label smudged'),
    ('LIPEMIC', 'lipemic'), ('SHORT_FILL', 'short fill');

CREATE TABLE departure_type (
    departure_type_id    text NOT NULL,
    departure_type_name  text NOT NULL,
    CONSTRAINT departure_type_pk PRIMARY KEY (departure_type_id),
    CONSTRAINT departure_type_name_uq UNIQUE (departure_type_name)
);
COMMENT ON TABLE  departure_type IS 'The ways a vial leaves stock. A vial with no departure is on hand.';
COMMENT ON COLUMN departure_type.departure_type_id IS 'Status code used in the monthly extract. Comes from outside (Palo Cristi layout 1.4).';
COMMENT ON COLUMN departure_type.departure_type_name IS 'Status wording used in the workbook.';
INSERT INTO departure_type VALUES ('S', 'Shipped'), ('U', 'Used up'), ('D', 'Destroyed');

CREATE TABLE thaw_reason (
    thaw_reason_id  text NOT NULL,
    description     text NOT NULL,
    CONSTRAINT thaw_reason_pk PRIMARY KEY (thaw_reason_id)
);
COMMENT ON TABLE  thaw_reason IS 'Why a vial was brought out and thawed on the bench.';
COMMENT ON COLUMN thaw_reason.thaw_reason_id IS 'Short code. Set in this script.';
COMMENT ON COLUMN thaw_reason.description IS 'The wording used in the thaw log.';
INSERT INTO thaw_reason VALUES
    ('ASSAY', 'Assay rerun'), ('QC', 'QC'), ('VOLUME', 'Volume check'), ('ALIQUOT', 'Sub-aliquot'),
    ('DNA', 'DNA extraction'), ('POOL', 'Mixed into a pool');

CREATE TABLE move_reason (
    move_reason_id  text NOT NULL,
    description     text NOT NULL,
    CONSTRAINT move_reason_pk PRIMARY KEY (move_reason_id)
);
COMMENT ON TABLE  move_reason IS 'Why a box or a single vial was moved.';
COMMENT ON COLUMN move_reason.move_reason_id IS 'Short code. Set in this script.';
COMMENT ON COLUMN move_reason.description IS 'The wording used in the moves log.';
INSERT INTO move_reason VALUES
    ('BOX_FULL', 'Box full'), ('CONSOLIDATE', 'Consolidating'), ('WRONG_BOX', 'Returned to wrong box, refiled'),
    ('SPACE', 'Space'), ('DEFROST', 'Defrost'), ('SORT', 'Sorting by type'),
    ('FREEZER_ALARM', 'Freezer alarm'), ('FREEZER_REPAIRED', 'Freezer repaired');

CREATE TABLE reading_mode (
    reading_mode_id  text NOT NULL,
    description      text NOT NULL,
    CONSTRAINT reading_mode_pk PRIMARY KEY (reading_mode_id)
);
COMMENT ON TABLE  reading_mode IS 'Why the freezer monitor saved a reading.';
COMMENT ON COLUMN reading_mode.reading_mode_id IS 'Code in the monitor file. Comes from outside.';
COMMENT ON COLUMN reading_mode.description IS 'What the code means.';
INSERT INTO reading_mode VALUES ('routine', 'Saved every four hours'), ('alarm', 'Saved every two minutes while the probe is in alarm');

CREATE TABLE laboratory (
    laboratory_id         integer GENERATED ALWAYS AS IDENTITY,
    laboratory_name       text NOT NULL,
    is_other_laboratory   boolean NOT NULL,
    CONSTRAINT laboratory_pk PRIMARY KEY (laboratory_id),
    CONSTRAINT laboratory_name_uq UNIQUE (laboratory_name)
);
COMMENT ON TABLE  laboratory IS 'Places we ship vials to.';
COMMENT ON COLUMN laboratory.laboratory_id IS 'Laboratory number. Generated.';
COMMENT ON COLUMN laboratory.laboratory_name IS 'Name as written on the shipment.';
COMMENT ON COLUMN laboratory.is_other_laboratory IS 'Yes if the consent forms count it as another laboratory. No for Encanto and Palo Cristi, which the forms name.';
INSERT INTO laboratory (laboratory_name, is_other_laboratory) VALUES
    ('Palo Cristi Animal Health', false), ('Rincon Genomics', true), ('Dos Cabezas Assay Works', true);

CREATE TABLE shipment_purpose (
    shipment_purpose_id  text NOT NULL,
    description          text NOT NULL,
    is_genetic_testing   boolean NOT NULL,
    CONSTRAINT shipment_purpose_pk PRIMARY KEY (shipment_purpose_id)
);
COMMENT ON TABLE  shipment_purpose IS 'What a shipment is for.';
COMMENT ON COLUMN shipment_purpose.shipment_purpose_id IS 'Short code. Set in this script.';
COMMENT ON COLUMN shipment_purpose.description IS 'The wording used on the shipment.';
COMMENT ON COLUMN shipment_purpose.is_genetic_testing IS 'Yes if the owner must have allowed genetic testing.';
INSERT INTO shipment_purpose VALUES
    ('CONFIRM', 'Confirmatory serology', false), ('GENETIC', 'Genetic', true), ('ASSAY_DEV', 'Assay development', false);

CREATE TABLE serology_test (
    serology_test_id  text NOT NULL,
    description       text NOT NULL,
    CONSTRAINT serology_test_pk PRIMARY KEY (serology_test_id)
);
COMMENT ON TABLE  serology_test IS 'The antibody tests reported for each draw.';
COMMENT ON COLUMN serology_test.serology_test_id IS 'Test name on the report. Comes from outside.';
COMMENT ON COLUMN serology_test.description IS 'What the test reports.';
INSERT INTO serology_test VALUES ('IgG', 'IgG antibody, reported as a titer'), ('IgM', 'IgM antibody, reported as positive or negative');

CREATE TABLE serology_outcome (
    serology_outcome_id  integer GENERATED ALWAYS AS IDENTITY,
    serology_test_id     text NOT NULL,
    outcome_as_reported  text NOT NULL,
    titer_reading        integer,
    description          text NOT NULL,
    CONSTRAINT serology_outcome_pk PRIMARY KEY (serology_outcome_id),
    CONSTRAINT serology_outcome_reported_uq UNIQUE (serology_test_id, outcome_as_reported),
    CONSTRAINT serology_outcome_test_uq UNIQUE (serology_outcome_id, serology_test_id),
    CONSTRAINT serology_outcome_serology_test_fk FOREIGN KEY (serology_test_id) REFERENCES serology_test (serology_test_id),
    CONSTRAINT serology_outcome_titer_ck CHECK (titer_reading BETWEEN 1 AND 256)
);
COMMENT ON TABLE  serology_outcome IS 'Every result the laboratory can report, and the number to use when titers are compared.';
COMMENT ON COLUMN serology_outcome.serology_outcome_id IS 'Outcome number. Generated.';
COMMENT ON COLUMN serology_outcome.serology_test_id IS 'The test this outcome belongs to.';
COMMENT ON COLUMN serology_outcome.outcome_as_reported IS 'The result exactly as printed on the report, including < and >=.';
COMMENT ON COLUMN serology_outcome.titer_reading IS 'Second half of the titer, for comparing: 1:16 is 16, <1:2 is read as 1 and >=1:256 as 256. Empty when the result is not a titer.';
COMMENT ON COLUMN serology_outcome.description IS 'The result in words.';
INSERT INTO serology_outcome (serology_test_id, outcome_as_reported, titer_reading, description) VALUES
    ('IgG', '<1:2', 1, 'Below the lowest dilution tested; read as 1:1'),
    ('IgG', '1:2', 2, 'Titer 1:2'), ('IgG', '1:4', 4, 'Titer 1:4'), ('IgG', '1:8', 8, 'Titer 1:8'),
    ('IgG', '1:16', 16, 'Titer 1:16'), ('IgG', '1:32', 32, 'Titer 1:32'), ('IgG', '1:64', 64, 'Titer 1:64'),
    ('IgG', '1:128', 128, 'Titer 1:128'), ('IgG', '>=1:256', 256, 'At or above the highest dilution tested; read as 1:256'),
    ('IgG', 'AC', NULL, 'No titer could be read. Taken to mean anticomplementary; to be confirmed'),
    ('IgM', 'Pos', NULL, 'Positive'), ('IgM', 'Neg', NULL, 'Negative');


-- ############################################################################
-- 2. CLINICS, DOGS AND OWNERS
-- ############################################################################

CREATE TABLE staff_member (
    staff_member_id  integer GENERATED ALWAYS AS IDENTITY,
    staff_name       text NOT NULL,
    CONSTRAINT staff_member_pk PRIMARY KEY (staff_member_id),
    CONSTRAINT staff_member_name_uq UNIQUE (staff_name)
);
COMMENT ON TABLE  staff_member IS 'Encanto staff who thaw, mix and move samples.';
COMMENT ON COLUMN staff_member.staff_member_id IS 'Staff number in this database. Generated.';
COMMENT ON COLUMN staff_member.staff_name IS 'Initial and last name as written in the logs.';

CREATE TABLE clinic (
    clinic_id       text NOT NULL,
    clinic_name     text NOT NULL,
    street_address  text NOT NULL,
    town            text NOT NULL,
    state_code      text NOT NULL,
    zip_code        text NOT NULL,
    phone_number    text NOT NULL,
    signed_up_on    date NOT NULL,
    time_zone_id    text NOT NULL,
    CONSTRAINT clinic_pk PRIMARY KEY (clinic_id),
    CONSTRAINT clinic_name_uq UNIQUE (clinic_name),
    CONSTRAINT clinic_time_zone_fk FOREIGN KEY (time_zone_id) REFERENCES time_zone (time_zone_id),
    CONSTRAINT clinic_id_ck CHECK (clinic_id ~ '^[A-Z]{3}$'),
    CONSTRAINT clinic_state_code_ck CHECK (state_code ~ '^[A-Z]{2}$'),
    CONSTRAINT clinic_zip_code_ck CHECK (zip_code ~ '^[0-9]{5}$')
);
COMMENT ON TABLE  clinic IS 'Veterinary clinics that enrol dogs and take draws.';
COMMENT ON COLUMN clinic.clinic_id IS 'Three letter clinic code that starts each subject number. Comes from outside.';
COMMENT ON COLUMN clinic.clinic_name IS 'Name of the clinic.';
COMMENT ON COLUMN clinic.street_address IS 'Street address.';
COMMENT ON COLUMN clinic.town IS 'Town.';
COMMENT ON COLUMN clinic.state_code IS 'Two letter state.';
COMMENT ON COLUMN clinic.zip_code IS 'ZIP code, kept as text so leading zeros stay.';
COMMENT ON COLUMN clinic.phone_number IS 'Clinic phone.';
COMMENT ON COLUMN clinic.signed_up_on IS 'Day the clinic joined the study.';
COMMENT ON COLUMN clinic.time_zone_id IS 'The clock on the clinic wall. Tube cards are written by this clock. CHI and GAL are an hour ahead of Phoenix from March to November.';

CREATE TABLE dog (
    dog_id            integer GENERATED ALWAYS AS IDENTITY,
    dog_name          text NOT NULL,
    breed_id          integer NOT NULL,
    sex_status_id     text NOT NULL,
    birth_date        date NOT NULL,
    microchip_number  text,
    CONSTRAINT dog_pk PRIMARY KEY (dog_id),
    CONSTRAINT dog_microchip_number_uq UNIQUE (microchip_number),
    CONSTRAINT dog_breed_fk FOREIGN KEY (breed_id) REFERENCES breed (breed_id),
    CONSTRAINT dog_sex_status_fk FOREIGN KEY (sex_status_id) REFERENCES sex_status (sex_status_id),
    CONSTRAINT dog_microchip_number_ck CHECK (microchip_number ~ '^[0-9]{15}$' AND microchip_number !~ '0{9}$')
);
COMMENT ON TABLE  dog IS 'One row for each real dog, however many subject numbers it has been given.';
COMMENT ON COLUMN dog.dog_id IS 'Dog number in this database. Generated.';
COMMENT ON COLUMN dog.dog_name IS 'Name of the dog.';
COMMENT ON COLUMN dog.breed_id IS 'Breed.';
COMMENT ON COLUMN dog.sex_status_id IS 'Sex, and whether spayed or neutered.';
COMMENT ON COLUMN dog.birth_date IS 'Birth date given by the owner.';
COMMENT ON COLUMN dog.microchip_number IS 'Full 15 digit microchip number. Empty if the dog has none on file or the copy we have lost its last nine digits.';

CREATE TABLE subject (
    subject_id             text NOT NULL,
    dog_id                 integer NOT NULL,
    dog_match_basis_id     text NOT NULL,
    clinic_id              text NOT NULL,
    enrolled_on            date NOT NULL,
    enrolment_weight_kg    numeric(5,1) NOT NULL,
    microchip_as_recorded  text,
    CONSTRAINT subject_pk PRIMARY KEY (subject_id),
    CONSTRAINT subject_dog_uq UNIQUE (subject_id, dog_id),
    CONSTRAINT subject_dog_fk FOREIGN KEY (dog_id) REFERENCES dog (dog_id),
    CONSTRAINT subject_dog_match_basis_fk FOREIGN KEY (dog_match_basis_id) REFERENCES dog_match_basis (dog_match_basis_id),
    CONSTRAINT subject_clinic_fk FOREIGN KEY (clinic_id) REFERENCES clinic (clinic_id),
    CONSTRAINT subject_id_ck CHECK (subject_id ~ '^[A-Z]{3}-[0-9]{3}$' AND left(subject_id, 3) = clinic_id),
    CONSTRAINT subject_enrolment_weight_ck CHECK (enrolment_weight_kg > 0)
);
COMMENT ON TABLE  subject IS 'An enrolment of a dog at a clinic. A dog that enrols at a second clinic gets a second subject number.';
COMMENT ON COLUMN subject.subject_id IS 'Subject number on the enrolment list. Comes from outside (the clinic).';
COMMENT ON COLUMN subject.dog_id IS 'The dog this subject number belongs to.';
COMMENT ON COLUMN subject.dog_match_basis_id IS 'How we decided it is that dog.';
COMMENT ON COLUMN subject.clinic_id IS 'Clinic that enrolled the dog and takes its draws under this number.';
COMMENT ON COLUMN subject.enrolled_on IS 'Day of enrolment.';
COMMENT ON COLUMN subject.enrolment_weight_kg IS 'Weight on the day of enrolment, in kilograms.';
COMMENT ON COLUMN subject.microchip_as_recorded IS 'Microchip number exactly as it stood in the workbook, including the 37 whose last nine digits became zeros. Kept until the chips are read again.';

CREATE TABLE owner (
    owner_id             integer GENERATED ALWAYS AS IDENTITY,
    initials             text NOT NULL,
    mobile_phone_number  text NOT NULL,
    CONSTRAINT owner_pk PRIMARY KEY (owner_id)
);
COMMENT ON TABLE  owner IS 'One row for each real person who owns or has owned a study dog. Personal data: do not send outside Encanto and Palo Cristi.';
COMMENT ON COLUMN owner.owner_id IS 'Person number in this database. Generated.';
COMMENT ON COLUMN owner.initials IS 'Initials of the owner.';
COMMENT ON COLUMN owner.mobile_phone_number IS 'Mobile number. Personal data.';

CREATE TABLE owner_number (
    owner_number_id  text NOT NULL,
    owner_id         integer NOT NULL,
    town             text NOT NULL,
    state_code       text NOT NULL,
    zip_code         text NOT NULL,
    CONSTRAINT owner_number_pk PRIMARY KEY (owner_number_id),
    CONSTRAINT owner_number_owner_fk FOREIGN KEY (owner_id) REFERENCES owner (owner_id),
    CONSTRAINT owner_number_id_ck CHECK (owner_number_id ~ '^OW-[0-9]{4}$'),
    CONSTRAINT owner_number_state_code_ck CHECK (state_code ~ '^[A-Z]{2}$'),
    CONSTRAINT owner_number_zip_code_ck CHECK (zip_code ~ '^[0-9]{5}$')
);
COMMENT ON TABLE  owner_number IS 'Owner numbers given out by the clinics. A person who enrols a dog at two clinics has two.';
COMMENT ON COLUMN owner_number.owner_number_id IS 'Owner number on the consent form. Comes from outside.';
COMMENT ON COLUMN owner_number.owner_id IS 'The person the number belongs to.';
COMMENT ON COLUMN owner_number.town IS 'Town given when this owner number was issued.';
COMMENT ON COLUMN owner_number.state_code IS 'State given when this owner number was issued.';
COMMENT ON COLUMN owner_number.zip_code IS 'ZIP code given when this owner number was issued.';

CREATE TABLE dog_ownership (
    dog_ownership_id          integer GENERATED ALWAYS AS IDENTITY,
    dog_id                    integer NOT NULL,
    owner_id                  integer NOT NULL,
    owned_from                date,
    owned_until               date,
    ownership_notice_type_id  text,
    CONSTRAINT dog_ownership_pk PRIMARY KEY (dog_ownership_id),
    CONSTRAINT dog_ownership_dog_uq UNIQUE (dog_ownership_id, dog_id),
    CONSTRAINT dog_ownership_dog_fk FOREIGN KEY (dog_id) REFERENCES dog (dog_id),
    CONSTRAINT dog_ownership_owner_fk FOREIGN KEY (owner_id) REFERENCES owner (owner_id),
    CONSTRAINT dog_ownership_notice_type_fk FOREIGN KEY (ownership_notice_type_id) REFERENCES ownership_notice_type (ownership_notice_type_id),
    CONSTRAINT dog_ownership_dates_ck CHECK (owned_until > owned_from),
    CONSTRAINT dog_ownership_notice_ck CHECK (ownership_notice_type_id IS NULL OR owned_from IS NOT NULL),
    CONSTRAINT dog_ownership_one_owner_ex EXCLUDE USING gist (dog_id WITH =, daterange(owned_from, owned_until) WITH &&) DEFERRABLE INITIALLY IMMEDIATE
);
COMMENT ON TABLE  dog_ownership IS 'Who owned a dog, and from when to when. Consent follows the person who owned the dog on the day of the draw.';
COMMENT ON COLUMN dog_ownership.dog_ownership_id IS 'Ownership number. Generated.';
COMMENT ON COLUMN dog_ownership.dog_id IS 'The dog.';
COMMENT ON COLUMN dog_ownership.owner_id IS 'The owner during this time.';
COMMENT ON COLUMN dog_ownership.owned_from IS 'Day the dog came to this owner. Empty for the owner at first enrolment.';
COMMENT ON COLUMN dog_ownership.owned_until IS 'Day the dog went to the next owner; that day belongs to the next owner. Empty while still the owner.';
COMMENT ON COLUMN dog_ownership.ownership_notice_type_id IS 'How we learned the dog had come to this owner. Empty for the owner at first enrolment.';


-- ############################################################################
-- 3. OWNER CONSENT
-- ############################################################################

CREATE TABLE signed_consent (
    signed_consent_id           integer GENERATED ALWAYS AS IDENTITY,
    tracker_row_number          integer,
    subject_id                  text NOT NULL,
    dog_id                      integer NOT NULL,
    dog_ownership_id            integer NOT NULL,
    owner_number_id             text NOT NULL,
    consent_form_version_id     text NOT NULL,
    consent_signing_reason_id   text NOT NULL,
    signed_on                   date NOT NULL,
    allows_genetic_testing      boolean,
    allows_other_laboratories   boolean,
    allows_keeping_after_study  boolean,
    covers_earlier_samples      boolean,
    has_tick_boxes              boolean NOT NULL GENERATED ALWAYS AS (allows_genetic_testing IS NOT NULL) STORED,
    CONSTRAINT signed_consent_pk PRIMARY KEY (signed_consent_id),
    CONSTRAINT signed_consent_tracker_row_uq UNIQUE (tracker_row_number),
    CONSTRAINT signed_consent_subject_fk FOREIGN KEY (subject_id, dog_id) REFERENCES subject (subject_id, dog_id) DEFERRABLE INITIALLY IMMEDIATE,
    CONSTRAINT signed_consent_dog_ownership_fk FOREIGN KEY (dog_ownership_id, dog_id) REFERENCES dog_ownership (dog_ownership_id, dog_id) DEFERRABLE INITIALLY IMMEDIATE,
    CONSTRAINT signed_consent_owner_number_fk FOREIGN KEY (owner_number_id) REFERENCES owner_number (owner_number_id),
    CONSTRAINT signed_consent_form_version_fk FOREIGN KEY (consent_form_version_id, has_tick_boxes) REFERENCES consent_form_version (consent_form_version_id, has_tick_boxes),
    CONSTRAINT signed_consent_signing_reason_fk FOREIGN KEY (consent_signing_reason_id) REFERENCES consent_signing_reason (consent_signing_reason_id),
    CONSTRAINT signed_consent_ticks_ck CHECK (num_nulls(allows_genetic_testing, allows_other_laboratories, allows_keeping_after_study, covers_earlier_samples) IN (0, 4))
);
COMMENT ON TABLE  signed_consent IS 'Every consent form an owner has signed. Old forms are kept, because samples can stay under them.';
COMMENT ON COLUMN signed_consent.signed_consent_id IS 'Consent number. Generated.';
COMMENT ON COLUMN signed_consent.tracker_row_number IS 'Row number in the old consent tracker. Empty for forms entered straight into this database.';
COMMENT ON COLUMN signed_consent.subject_id IS 'Subject number written on the form. The form covers the dog, not only this number.';
COMMENT ON COLUMN signed_consent.dog_id IS 'The dog. Held here so the database can refuse a form whose subject number and ownership are for different dogs.';
COMMENT ON COLUMN signed_consent.dog_ownership_id IS 'The ownership the form was signed under. The form covers only samples taken in that ownership.';
COMMENT ON COLUMN signed_consent.owner_number_id IS 'Owner number written on the form.';
COMMENT ON COLUMN signed_consent.consent_form_version_id IS 'Version of the form.';
COMMENT ON COLUMN signed_consent.consent_signing_reason_id IS 'Why the form was signed.';
COMMENT ON COLUMN signed_consent.signed_on IS 'Day the owner signed. The form covers samples from this day on.';
COMMENT ON COLUMN signed_consent.allows_genetic_testing IS 'Owner ticked genetic testing. Empty on form 1.2, which forbids it.';
COMMENT ON COLUMN signed_consent.allows_other_laboratories IS 'Owner ticked sending samples to laboratories other than Encanto and Palo Cristi. Empty on form 1.2, which forbids it.';
COMMENT ON COLUMN signed_consent.allows_keeping_after_study IS 'Owner ticked keeping samples after the study ends. Empty on form 1.2, which says nothing about it.';
COMMENT ON COLUMN signed_consent.covers_earlier_samples IS 'Owner ticked that the form also covers samples already taken while they owned the dog. Empty on form 1.2, which does not offer it.';
COMMENT ON COLUMN signed_consent.has_tick_boxes IS 'Worked out from the ticks. Lets the database check that ticks are present on form 2.0 and absent on form 1.2.';

CREATE TABLE consent_withdrawal (
    consent_withdrawal_id  integer GENERATED ALWAYS AS IDENTITY,
    subject_id             text NOT NULL,
    dog_id                 integer NOT NULL,
    dog_ownership_id       integer NOT NULL,
    notice_received_on     date NOT NULL,
    entered_on             date NOT NULL,
    CONSTRAINT consent_withdrawal_pk PRIMARY KEY (consent_withdrawal_id),
    CONSTRAINT consent_withdrawal_ownership_uq UNIQUE (dog_ownership_id),
    CONSTRAINT consent_withdrawal_subject_fk FOREIGN KEY (subject_id, dog_id) REFERENCES subject (subject_id, dog_id) DEFERRABLE INITIALLY IMMEDIATE,
    CONSTRAINT consent_withdrawal_dog_ownership_fk FOREIGN KEY (dog_ownership_id, dog_id) REFERENCES dog_ownership (dog_ownership_id, dog_id) DEFERRABLE INITIALLY IMMEDIATE,
    CONSTRAINT consent_withdrawal_dates_ck CHECK (entered_on >= notice_received_on)
);
COMMENT ON TABLE  consent_withdrawal IS 'An owner''s notice to stop. It reaches every sample taken from the dog, under any subject number, while that person owned it.';
COMMENT ON COLUMN consent_withdrawal.consent_withdrawal_id IS 'Withdrawal number. Generated.';
COMMENT ON COLUMN consent_withdrawal.subject_id IS 'Subject number the notice was entered against.';
COMMENT ON COLUMN consent_withdrawal.dog_id IS 'The dog. Held here so the database can refuse a subject number and ownership that are for different dogs.';
COMMENT ON COLUMN consent_withdrawal.dog_ownership_id IS 'The ownership the notice ends consent for.';
COMMENT ON COLUMN consent_withdrawal.notice_received_on IS 'Day the clinic received the notice. The withdrawal counts from this day.';
COMMENT ON COLUMN consent_withdrawal.entered_on IS 'Day Encanto put it in the tracker. Often later than the notice.';


-- ############################################################################
-- 4. DRAWS AND SEROLOGY
-- ############################################################################

CREATE TABLE draw (
    draw_id     text NOT NULL,
    subject_id  text NOT NULL,
    visit_id    text NOT NULL,
    drawn_at    timestamptz NOT NULL,
    arrived_at  timestamptz NOT NULL,
    frozen_at   timestamptz NOT NULL,
    carrier_id  integer NOT NULL,
    CONSTRAINT draw_pk PRIMARY KEY (draw_id),
    CONSTRAINT draw_subject_visit_uq UNIQUE (subject_id, visit_id),
    CONSTRAINT draw_subject_fk FOREIGN KEY (subject_id) REFERENCES subject (subject_id),
    CONSTRAINT draw_visit_fk FOREIGN KEY (visit_id) REFERENCES visit (visit_id),
    CONSTRAINT draw_carrier_fk FOREIGN KEY (carrier_id) REFERENCES carrier (carrier_id),
    CONSTRAINT draw_id_ck CHECK (draw_id ~ '^DR-[0-9]{5}$'),
    CONSTRAINT draw_times_ck CHECK (drawn_at < arrived_at AND arrived_at <= frozen_at)
);
COMMENT ON TABLE  draw IS 'One visit by one dog to one clinic, with the tubes taken that day.';
COMMENT ON COLUMN draw.draw_id IS 'Draw number. Comes from outside (the lab''s numbering).';
COMMENT ON COLUMN draw.subject_id IS 'Subject number the draw was taken under.';
COMMENT ON COLUMN draw.visit_id IS 'Which planned visit it was.';
COMMENT ON COLUMN draw.drawn_at IS 'Moment of the draw. Entered by the clinic''s own clock and stored as a true moment, so it can be compared with Phoenix times.';
COMMENT ON COLUMN draw.arrived_at IS 'Moment the carrier handed the tubes over at Encanto. Phoenix clock.';
COMMENT ON COLUMN draw.frozen_at IS 'Moment the vials went into a freezer. Phoenix clock.';
COMMENT ON COLUMN draw.carrier_id IS 'Who brought the tubes.';

CREATE TABLE serology_report (
    serology_report_id           text NOT NULL,
    draw_id                      text NOT NULL,
    serology_test_id             text NOT NULL,
    serology_outcome_id          integer NOT NULL,
    reported_on                  date NOT NULL,
    replaced_serology_report_id  text,
    CONSTRAINT serology_report_pk PRIMARY KEY (serology_report_id),
    CONSTRAINT serology_report_same_test_uq UNIQUE (serology_report_id, draw_id, serology_test_id),
    CONSTRAINT serology_report_replaced_uq UNIQUE (replaced_serology_report_id),
    CONSTRAINT serology_report_draw_fk FOREIGN KEY (draw_id) REFERENCES draw (draw_id),
    CONSTRAINT serology_report_outcome_fk FOREIGN KEY (serology_outcome_id, serology_test_id) REFERENCES serology_outcome (serology_outcome_id, serology_test_id),
    CONSTRAINT serology_report_replaced_fk FOREIGN KEY (replaced_serology_report_id, draw_id, serology_test_id) REFERENCES serology_report (serology_report_id, draw_id, serology_test_id),
    CONSTRAINT serology_report_id_ck CHECK (serology_report_id ~ '^R-[0-9]{5}$'),
    CONSTRAINT serology_report_replaced_ck CHECK (replaced_serology_report_id <> serology_report_id)
);
COMMENT ON TABLE  serology_report IS 'Antibody results. A correction is a new report that points to the one it replaces; both are kept.';
COMMENT ON COLUMN serology_report.serology_report_id IS 'Report number. Comes from outside (the laboratory).';
COMMENT ON COLUMN serology_report.draw_id IS 'The draw that was tested.';
COMMENT ON COLUMN serology_report.serology_test_id IS 'Which test.';
COMMENT ON COLUMN serology_report.serology_outcome_id IS 'The result.';
COMMENT ON COLUMN serology_report.reported_on IS 'Day the result was reported.';
COMMENT ON COLUMN serology_report.replaced_serology_report_id IS 'The earlier report this one corrects. Must be for the same draw and test. Empty on an original report.';


-- ############################################################################
-- 5. VIALS, POOLS AND THAWS
-- ############################################################################

CREATE TABLE shipment (
    shipment_id          text NOT NULL,
    shipped_on           date NOT NULL,
    laboratory_id        integer NOT NULL,
    shipment_purpose_id  text NOT NULL,
    CONSTRAINT shipment_pk PRIMARY KEY (shipment_id),
    CONSTRAINT shipment_shipped_on_uq UNIQUE (shipment_id, shipped_on),
    CONSTRAINT shipment_laboratory_fk FOREIGN KEY (laboratory_id) REFERENCES laboratory (laboratory_id),
    CONSTRAINT shipment_purpose_fk FOREIGN KEY (shipment_purpose_id) REFERENCES shipment_purpose (shipment_purpose_id),
    CONSTRAINT shipment_id_ck CHECK (shipment_id ~ '^SH-[0-9]{2}-[0-9]{3}$')
);
COMMENT ON TABLE  shipment IS 'A parcel of vials sent on one day to one place for one purpose.';
COMMENT ON COLUMN shipment.shipment_id IS 'Shipment number. Comes from outside (the lab''s numbering).';
COMMENT ON COLUMN shipment.shipped_on IS 'Day it left Encanto.';
COMMENT ON COLUMN shipment.laboratory_id IS 'Where it went.';
COMMENT ON COLUMN shipment.shipment_purpose_id IS 'What it was for.';

CREATE TABLE pool (
    pool_id                   text NOT NULL,
    mixed_at                  timestamptz NOT NULL,
    mixed_by_staff_member_id  integer NOT NULL,
    CONSTRAINT pool_pk PRIMARY KEY (pool_id),
    CONSTRAINT pool_mixed_at_uq UNIQUE (pool_id, mixed_at),
    CONSTRAINT pool_staff_member_fk FOREIGN KEY (mixed_by_staff_member_id) REFERENCES staff_member (staff_member_id),
    CONSTRAINT pool_id_ck CHECK (pool_id ~ '^PL-[0-9]{2,}$')
);
COMMENT ON TABLE  pool IS 'A control serum mixed from several vials.';
COMMENT ON COLUMN pool.pool_id IS 'Pool number, never reused. Comes from outside (the lab''s numbering).';
COMMENT ON COLUMN pool.mixed_at IS 'Moment it was mixed. Phoenix clock.';
COMMENT ON COLUMN pool.mixed_by_staff_member_id IS 'Who mixed it.';

CREATE TABLE vial (
    vial_id               integer GENERATED ALWAYS AS IDENTITY,
    label                 text NOT NULL,
    sample_type_id        text NOT NULL,
    draw_id               text,
    source_vial_id        integer,
    pool_id               text,
    made_at               timestamptz NOT NULL,
    filled_volume_ul      integer NOT NULL,
    source_volume_ul      integer,
    vial_condition_id     text,
    departure_type_id     text,
    left_on               date,
    shipment_id           text,
    shipment_line_number  integer,
    shipped_volume_ul     integer,
    CONSTRAINT vial_pk PRIMARY KEY (vial_id),
    CONSTRAINT vial_pool_uq UNIQUE (pool_id),
    CONSTRAINT vial_sample_type_uq UNIQUE (vial_id, sample_type_id),
    CONSTRAINT vial_shipment_line_uq UNIQUE (shipment_id, shipment_line_number),
    CONSTRAINT vial_sample_type_fk FOREIGN KEY (sample_type_id) REFERENCES sample_type (sample_type_id),
    CONSTRAINT vial_draw_fk FOREIGN KEY (draw_id) REFERENCES draw (draw_id),
    CONSTRAINT vial_source_vial_fk FOREIGN KEY (source_vial_id) REFERENCES vial (vial_id),
    CONSTRAINT vial_pool_fk FOREIGN KEY (pool_id, made_at) REFERENCES pool (pool_id, mixed_at),
    CONSTRAINT vial_vial_condition_fk FOREIGN KEY (vial_condition_id) REFERENCES vial_condition (vial_condition_id),
    CONSTRAINT vial_departure_type_fk FOREIGN KEY (departure_type_id) REFERENCES departure_type (departure_type_id),
    CONSTRAINT vial_shipment_fk FOREIGN KEY (shipment_id, left_on) REFERENCES shipment (shipment_id, shipped_on),
    CONSTRAINT vial_label_ck CHECK (label ~ '^HV[0-9]{6}$'),
    CONSTRAINT vial_one_origin_ck CHECK (num_nonnulls(draw_id, source_vial_id, pool_id) = 1),
    CONSTRAINT vial_origin_type_ck CHECK (
           (sample_type_id = 'POOL' AND pool_id IS NOT NULL)
        OR (sample_type_id = 'EDT'  AND draw_id IS NOT NULL)
        OR (sample_type_id = 'DNA'  AND source_vial_id IS NOT NULL)
        OR (sample_type_id = 'SER'  AND pool_id IS NULL)),
    CONSTRAINT vial_filled_volume_ck CHECK (filled_volume_ul > 0),
    CONSTRAINT vial_source_volume_ck CHECK (source_volume_ul IS NULL OR (source_volume_ul > 0 AND source_vial_id IS NOT NULL)),
    CONSTRAINT vial_departure_ck CHECK (num_nonnulls(departure_type_id, left_on) IN (0, 2)),
    CONSTRAINT vial_left_after_made_ck CHECK (left_on >= (made_at AT TIME ZONE 'America/Phoenix')::date),
    CONSTRAINT vial_mixing_tube_ck CHECK (sample_type_id <> 'POOL' OR left_on IS NULL OR left_on = (made_at AT TIME ZONE 'America/Phoenix')::date),
    CONSTRAINT vial_shipped_ck CHECK (num_nonnulls(shipment_id, shipment_line_number, shipped_volume_ul) = CASE WHEN departure_type_id = 'S' THEN 3 ELSE 0 END),
    CONSTRAINT vial_shipped_volume_ck CHECK (shipped_volume_ul > 0 AND shipped_volume_ul <= filled_volume_ul),
    CONSTRAINT vial_label_rest_ex EXCLUDE USING gist (
        label WITH =,
        daterange((made_at AT TIME ZONE 'America/Phoenix')::date, left_on + 21) WITH &&)
);
COMMENT ON TABLE  vial IS 'One physical tube. Each tube has its own row for good, even when its label number is later put on another tube.';
COMMENT ON COLUMN vial.vial_id IS 'Permanent number of the tube in this database, never reused. Generated.';

… (the rest is in the original file)
```
