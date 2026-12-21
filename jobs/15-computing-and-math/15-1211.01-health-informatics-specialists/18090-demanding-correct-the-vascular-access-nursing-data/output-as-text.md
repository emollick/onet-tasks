# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## VAD\_model\_v0.4\_specification.docx

[Open the file](output/VAD_model_v0.4_specification.docx) · Word document, 1.7 MB

For Jin Hall and Hassan Reynolds. Draft for sign-off, 14 May 2026. Replaces vad_model_v0.3 of 7 May. Goes with the workbook VAD_model_v0.4_workbook.xlsx, which holds the rules (R01 to R59), the answers to EN-31, the line type map and the expected results.

#### 1. What to do

- **Do not build v0.3.** It fixes "central" in the class, stops at the line when the nurses work by the lumen, and loses a port when its needle comes out. The first of these could not be repaired after go-live, because your framework does not let a record change its class.

- **Start on Monday the 18th from sections 2 to 6.** Nine clinical decisions are still with Deborah Papadakis and one with Mary Day. We built the tables so that the clinical answers change rules only. The one answer that could change a table is D8, who keeps an office list until October. We have asked for it by 22 May.

- **Build A, B, C, D, E, F, H and I for June.** That is 34 of 34 points. G (intervals by patient) and J (order linked to a lumen) wait for October, because their facts are already kept in the order as received and can be rearranged then. Section 7 has the reasons and what to do meanwhile.

- **Send copy-forward in the July patch, changed.** As described in EN-31 it would copy findings nobody made.

**We need from you by Friday 15 May:** whether the five things in section 7.4, which the new model needs and EN-31 does not price, fit in the estimates. June has no points to spare. If they do not fit, F comes out first.

#### What changed from v0.3, and why

[TABLE]

#### 2. How to read the model

- **Nothing is overwritten.** The nurse adds chart entries. What is true now is worked out from the entries that are CURRENT, in the order they happened.

- **Names that start with / are worked out when read.** If you keep a copy for speed, rebuild it when an entry arrives or is struck, when a needle goes in or out, when an order changes and when the policy table changes.

- **A class is used only where the difference can never change.** A port will never have an external length. Anything that can change, or can be picked wrongly, is an attribute.

- **Lumens are created with the device.** Creating a device asks how many lumens it has and what to call them. One lumen is called "single".

#### 3. Class diagram

(picture: Class diagram part 1: Patient, Device, ExternalCatheter, ImplantedPort, Lumen, OcclusionEpisode, Visit, Nurse, Order, Therapy, CareInterval)

**Figure 1. People, devices and orders.** "enum" means a fixed list: the values are in section 6. \[0..1\] means the value may be empty. DueItem and RunCheck are worked out, not stored, so they are not drawn (sections 5.5 and 5.6).

(picture: Class diagram part 2: ChartEntry and its nine subclasses with their links to Device, Lumen, ExternalCatheter, TipLocation and OcclusionEpisode)

**Figure 2. What gets charted.** Each chart entry is about one device or one lumen. Device, Lumen, Visit and OcclusionEpisode are the same classes as in figure 1.

#### 4. State diagrams

All states except those of Order, Patient and ChartEntry are worked out from entries. Nobody sets them by hand.

##### 4.1 Device

(picture: 4.1 Device)

Nothing else ends a device. Needle out, therapy finished and patient discharged all leave it IN_PLACE (R01). A removed device cannot come back. A removal charted in error is corrected by clearing removedAt, and the history keeps the mistake.

##### 4.2 Tip position

(picture: 4.2 Tip position)

Device.tipStatus. The rule is in section 5.2. For a port, a tunneled catheter or a short peripheral catheter no external length is measured, so only a new report or film changes the status.

##### 4.3 Lumen function

(picture: 4.3 Lumen function)

Lumen.functionState. Each new assessment sets the state, whatever it was before, so every state can follow every other. Section 5.3 gives the table. NOT_ASSESSED always shows the last real result and its date.

##### 4.4 Port side

(picture: 4.4 Port side)

Lumen.accessState, for each side of a port. On needle out, the dressing, connector and needle dates for that side become NONE and the 28-day flush starts. The device stays IN_PLACE.

##### 4.5 Occlusion episode

(picture: 4.5 Occlusion episode)

A STIFF or NOT_ASSESSED finding changes nothing. dosesLeft is 2 when the episode opens and goes down by one with each dose, whatever its result. A dose whose outcome is still PENDING leaves the state OPEN.

##### 4.6 Chart entry

(picture: 4.6 Chart entry)

A struck entry cannot be restored. If the strike was a mistake, chart the care again with its true time.

##### 4.7 Due item

(picture: 4.7 Due item)

Gray arrows: the dressing is found damp, loosened or soiled, or the nurse wants a closer look, or the connector or dressing was changed on a date nobody knows. Care done on a known date returns the item to NOT_DUE from any state.

##### 4.8 Patient service

(picture: 4.8 Patient service)

The hour of each change matters, because the line-day count looks at 23:59.

##### 4.9 Order

(picture: 4.9 Order)

As received from pharmacy or a provider's office. The tablet never moves an order from one state to another (R47). A renewed order is checked again like a new one: in C05 the parenteral nutrition order renewed itself three weeks after the provider said no TPN.

#### 5. How the worked-out values are calculated

##### 5.1 Order of entries, and dates

1\. Use only entries with entryStatus CURRENT, in visits that are CURRENT.

2\. sortAt is eventAt when datePrecision is TIME. For DATE it is 23:59 of that date, or the start of the visit if that is earlier. For UNKNOWN it is the start of the visit in which it was charted.

3\. The latest entry is the one with the latest sortAt. If two are equal, the one received later is the latest.

4\. A date is the calendar date in Pacific time. Store times with their offset.

##### 5.2 Tip status

1\. T is the latest TipConfirmation. If there is none, the status is UNCONFIRMED.

2\. The reference length is T.referenceLengthCm. If it is empty, skip step 4. On a PICC or midline, also show "placement length missing".

3\. If T.tipLocation is not therapyCentral, the status is NOT_CENTRAL.

4\. Otherwise, if any CatheterMeasurement after T has an external length more than 2.0 cm away from the reference, in or out, the status is UNCONFIRMED. A change of exactly 2.0 does not count. It stays UNCONFIRMED until a new TipConfirmation, even if a later reading is closer. If the reading was a mistake, strike it.

5\. Otherwise the status is CENTRAL.

A change of more than 2.0 cm also shows a same-day report reminder until reportedToProviderAt is filled. So does an arm circumference 3 cm or more above the first reading when swellingOrPain is true.

**The pharmacy release check** asks one question and gets one answer: yes when the status is CENTRAL, no otherwise. Send the reason with the no if the pharmacy system can show it. The place of the tip decides as follows. D9 and M1 ask for signatures on these two columns.

| **TipLocation code**                                                      | **therapyCentral** | **surveillanceCentral** |
|---------------------------------------------------------------------------|--------------------|-------------------------|
| CAVOATRIAL_JUNCTION, LOWER_SVC, SVC (level not stated), RIGHT_ATRIUM, IVC | yes                | yes                     |
| BRACHIOCEPHALIC, SUBCLAVIAN, INTERNAL_JUGULAR, ILIAC, FEMORAL             | no                 | yes                     |
| AXILLARY, UPPER_ARM, FOREARM_OR_HAND, UNKNOWN                             | no                 | no                      |

##### 5.3 Lumen function

Take the latest LumenAssessment and read down. The first line that fits gives the state. If there is no assessment, the state is NOT_ASSESSED.

| **flush**                  | **bloodReturn** | **functionState** | **What Latoya Barnes called it** |
|----------------------------|-----------------|-------------------|----------------------------------|
| BLOCKED                    | any             | BLOCKED           | Nothing in, nothing out          |
| any other                  | NO              | NO_BLOOD_RETURN   | Flushes but won't give           |
| NOT_ASSESSED in either one |                 | NOT_ASSESSED      | "I didn't look" (Gabriel Hanson) |
| STIFF                      | YES             | STIFF             | Stiff, you're working            |
| EASY                       | YES             | PATENT            | Good                             |

##### 5.4 Occlusion episodes

Rebuild the episodes of a lumen whenever an assessment or a dose for it arrives or is struck. Read its entries in order of sortAt:

1\. NO_BLOOD_RETURN or BLOCKED, and no episode is open: open one at that time.

2\. An alteplase dose, and no episode is open: open one at that time. The finding is late or missing.

3\. PATENT, and an episode is open: close it as RESOLVED at that time.

4\. The device is removed: close it as LUMEN_GONE.

5\. A dose belongs to the episode that was open when it was given.

##### 5.5 Due dates

One DueItem for each dressing, connector, port needle and port flush that applies. It is not a table. It carries: item, device or lumen, dueOn (a date, NOW or NONE), status, and basis (entry, its date, days, and "Policy Rev. 6" or the order number).

| **Item**    | **Applies when**                                                                       | **Counts from**                                                          | **Days (June constants)**    | **NOW when**                                                                                                            |
|-------------|----------------------------------------------------------------------------------------|--------------------------------------------------------------------------|------------------------------|-------------------------------------------------------------------------------------------------------------------------|
| Dressing    | External catheter IN_PLACE, or a side of a port is ACCESSED (one for each needle)      | Latest DressingChange. On a port, one that covers the needle now in      | 7 if TRANSPARENT, 2 if GAUZE | Latest change has no known date, or there is none, or a later SiteCheck says DAMP, LOOSENED, SOILED or closerLookNeeded |
| Connector   | Each lumen of an external catheter IN_PLACE, used or not. Each ACCESSED side of a port | Latest ConnectorChange on that lumen, on a port since the needle went in | 7                            | Latest change has no known date, or there is none                                                                       |
| Port needle | Side is ACCESSED                                                                       | Needle in                                                                | 7                            | Date of needle in not known                                                                                             |
| Port flush  | Side is NOT_ACCESSED                                                                   | The later of latest PortFlush and needle out                             | 28                           | Neither is known                                                                                                        |

dueOn = date counted from + days. Compare with today: before dueOn is NOT_DUE, the same date is DUE_TODAY, after it is OVERDUE. A catheter of kind DIALYSIS has no due items for us. Items keep counting while the patient is in hospital.

**From October (G):** days is the smaller of the policy days and intervalDays of a CARE order that is in force for that item and patient. An order with more days than policy is used only when donApprovedOn is filled, and then replaces the policy days. When an order starts, the item is recalculated from the last change. If that gives a date before the order date, it is due on the order date.

##### 5.6 Stop and call

RunCheck is worked out for each THERAPY order that is ACTIVE. It answers YES, or STOP AND CALL with every reason that applies. It is advice. It never changes an order or blocks charting (R47). NOT_VASCULAR therapies are not checked.

|     | **STOP AND CALL when**                                                                                         | **June, on a device with more than one lumen**                                                                                    |
|-----|----------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------|
| S1  | accessNeed is CENTRAL and tipStatus is not CENTRAL                                                             | Same. The tip belongs to the device, so nothing is lost                                                                           |
| S2  | vesicant, and the lumen has not been found PATENT in this visit. Before a visit starts, use the latest finding | Stop if **any** lumen is not PATENT. This can stop a drug ordered on the good side. The nurse calls, and that is the safe mistake |
| S3  | the lumen is BLOCKED                                                                                           | Stop only if all lumens are BLOCKED. If one is, show "purple is blocked. Order says: PICC, red"                                   |
| S4  | ownLumen is true and another active THERAPY order uses the same lumen                                          | Not checked. Show the two order texts together                                                                                    |
| S5  | the catheter is DIALYSIS and there is no nephrology order on file                                              | Same                                                                                                                              |
| S6  | the device or lumen the order points to has been removed                                                       | Same for the device                                                                                                               |

These show a notice and do not stop: a lumen with NO_BLOOD_RETURN or STIFF when the drug is not a vesicant, a lumen NOT_ASSESSED when the drug is not a vesicant, a length change waiting to be reported, and anything late (R48). A port side that is NOT_ACCESSED shows "needs a needle first".

**Which device an order belongs to.** If pharmacy's text fits exactly one device in place, link it. If it fits none or several, show it as not linked and let the office pick. When a device is removed or exchanged, do not move its orders. They stop under S6 until pharmacy continues them and they are linked again, as in C08.

##### 5.7 Line-days

For each calendar date, count 1 for each patient who meets all of these at 23:59 Pacific time:

1\. serviceStatus is ON_SERVICE. IN_HOSPITAL does not count.

2\. There is at least one device with designatedCentralFrom on or before that date, placed on or before that date, and not removed by then.

Two central lines still count 1. A port counts with or without a needle. A line whose tip has moved still counts. The report (K) should also list devices in place with no tip confirmation, so Mary Day can see who is left out. The twelve cases give 281 for April 2026.

#### 6. Classes and attributes

**Kind:** S stored, H stored with dated history, W worked out when read. **Item:** the EN-31 item that brings it. "now" means it is in v0.3 or in today's tables, sometimes under another name. \* means it is needed and EN-31 does not price it (section 7.4). Orange waits for October.

###### Patient

A person on our service. One record per person, kept across readmissions.

| **Attribute**     | **Type and values**                     | **Kind** | **Item** | **Definition**                                                                                                                        |
|-------------------|-----------------------------------------|----------|----------|---------------------------------------------------------------------------------------------------------------------------------------|
| **patientId**     | UUID                                    | S        | now      | As today.                                                                                                                             |
| **serviceStart**  | Date                                    | H        | now      | First day of the current period on service. A readmission sets a new date; the old one stays in history.                              |
| **serviceStatus** | {ON\_​SERVICE, IN\_​HOSPITAL, DISCHARGED} | H        | \*       | Each change is kept with the date and time it took effect. IN_HOSPITAL is new. The line-day count reads the status at 23:59 each day. |

###### Device (abstract)

One vascular access device in one patient, from placement to removal. Replaces Line. Nothing except removal ends it.

| **Attribute**              | **Type and values**                                                | **Kind** | **Item** | **Definition**                                                                                                                                                           |
|----------------------------|--------------------------------------------------------------------|----------|----------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **deviceId**               | UUID                                                               | S        | A        | Identity. Never reused, and never carried over to a replacement catheter.                                                                                                |
| **lineRef**                | String                                                             | S        | now      | The LN- number the staff already use.                                                                                                                                    |
| **placedDate**             | Date, may be empty                                                 | S        | now      | From the placement report. Not edited when a catheter is exchanged.                                                                                                      |
| **placedAt**               | String                                                             | S        | now      | Facility that placed it.                                                                                                                                                 |
| **site**                   | String                                                             | S        | now      | Vein and side, and the exit site for a tunneled catheter. Example: "R IJ, exit R chest".                                                                                 |
| **brand**                  | String, may be empty                                               | S        | A        | What is printed on it: Hickman, Broviac, Mediport. No rule reads it.                                                                                                     |
| **valved**                 | {YES, NO, UNKNOWN}                                                 | S        | A        | YES means lock with sodium chloride only (policy 6.3). Groshong devices are YES. UNKNOWN shows a prompt to find out.                                                     |
| **powerInjectable**        | {YES, NO, UNKNOWN}                                                 | S        | A        | Rated for power injection. Information only.                                                                                                                             |
| **removedAt**              | DateTime, may be empty                                             | H        | A        | When it came out of the patient. Empty while it is in. This alone decides state.                                                                                         |
| **removedBy**              | String, may be empty                                               | S        | A        | Our nurse, or the facility.                                                                                                                                              |
| **removalReason**          | {THERAPY\_​COMPLETE, EXCHANGED, OCCLUSION, INFECTION, MOVED, OTHER} | S        | A        | Required with removedAt. EXCHANGED when another catheter went in over the wire.                                                                                          |
| **removedLengthCm**        | Decimal, may be empty                                              | S        | A        | Length taken out. Policy 13.1, PICC and midline.                                                                                                                         |
| **tipCondition**           | String, may be empty                                               | S        | A        | Example: "intact". Policy 13.1, PICC and midline.                                                                                                                        |
| **/state**                 | {IN\_​PLACE, REMOVED}                                               | W        | A        | REMOVED when removedAt is filled, otherwise IN_PLACE.                                                                                                                    |
| **/tipStatus**             | {CENTRAL, NOT\_​CENTRAL, UNCONFIRMED}                               | W        | C        | Where the tip is now, as far as we know. Section 5.2. Read by the pharmacy release check and the stop-and-call check. Never read by the line-day count.                  |
| **/referenceLengthCm**     | Decimal, may be empty                                              | W        | C        | referenceLengthCm of the latest tip confirmation. Section 5.2.                                                                                                           |
| **/designatedCentralFrom** | Date, may be empty                                                 | W        | C        | Date of the earliest tip confirmation in a place Mary Day counts as central. Once filled, it holds until removal even if the tip moves. Read by the line-day count only. |

###### ExternalCatheter, a kind of Device

A device with part of it outside the skin: everything on the list except ports.

| **Attribute**    | **Type and values**                                                                                | **Kind** | **Item** | **Definition**                                                                                                                                             |
|------------------|----------------------------------------------------------------------------------------------------|----------|----------|------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **catheterKind** | {PICC, MIDLINE, TUNNELED, NONTUNNELED\_​CVC, SHORT\_​PERIPHERAL, EXTENDED\_​DWELL, DIALYSIS, UNKNOWN} | H        | A        | What was placed. A wrong pick is corrected here without ending the record. It is not changed because a tip moved, and no rule works out "central" from it. |

###### ImplantedPort, a kind of Device

A port under the skin. It is a class of its own because only a port has needles, only a port is flushed every 28 days while not in use, and a port never has an external length. None of that can change during its life.

###### Lumen

One channel through a device. A double PICC has two, a double port has two. Created with the device and ends with it.

| **Attribute**          | **Type and values**                                        | **Kind** | **Item** | **Definition**                                                                                                                               |
|------------------------|------------------------------------------------------------|----------|----------|----------------------------------------------------------------------------------------------------------------------------------------------|
| **lumenId**            | UUID                                                       | S        | A        | Identity.                                                                                                                                    |
| **label**              | String                                                     | H        | A        | What the nurse calls it: red, purple, medial, lateral, "taped". Free text, no logic. Colors change by maker. Use "single" when there is one. |
| **/functionState**     | {PATENT, STIFF, NO\_​BLOOD\_​RETURN, BLOCKED, NOT\_​ASSESSED} | W        | D        | From the latest current assessment. Section 5.3.                                                                                             |
| **/lastAssessedState** | same list without NOT\_​ASSESSED, may be empty              | W        | D        | The latest result that is not NOT_ASSESSED. Shown beside NOT_ASSESSED.                                                                       |
| **/lastAssessedAt**    | DateTime, may be empty                                     | W        | D        | When that result was found.                                                                                                                  |
| **/accessState**       | {ACCESSED, NOT\_​ACCESSED}                                  | W        | B        | Ports only. ACCESSED while the lumen has a PortAccess with no needleOutAt.                                                                   |

###### OcclusionEpisode

One clot problem in one lumen, from the first bad finding until it is written that it worked.

| **Attribute**   | **Type and values**                   | **Kind** | **Item** | **Definition**                                                                        |
|-----------------|---------------------------------------|----------|----------|---------------------------------------------------------------------------------------|
| **episodeId**   | UUID                                  | S        | I        | Identity.                                                                             |
| **openedAt**    | DateTime                              | S        | I        | Time of the finding that opened it. Set by the procedure in section 5.4, never typed. |
| **closedAt**    | DateTime, may be empty                | S        | I        | Time of the finding or removal that closed it. Same procedure.                        |
| **closeReason** | {RESOLVED, LUMEN\_​GONE}, may be empty | S        | I        | RESOLVED: a later PATENT finding. LUMEN_GONE: the device was removed.                 |
| **/dosesLeft**  | Integer 0 to 2                        | W        | I        | 2 minus the current alteplase doses in this episode, never below 0.                   |
| **/state**      | {OPEN, CALL\_​PROVIDER, CLOSED}        | W        | I        | CALL_PROVIDER when two doses have been given and the second had no result.            |

###### Visit

One nurse contact with one patient, at home or by phone. It may cover several devices.

| **Attribute**                        | **Type and values**                            | **Kind** | **Item** | **Definition**                                                                                     |
|--------------------------------------|------------------------------------------------|----------|----------|----------------------------------------------------------------------------------------------------|
| **visitId**                          | UUID                                           | S        | now      | Identity.                                                                                          |
| **visitType**                        | {START\_​OF\_​CARE, ROUTINE, PRN, PHONE, RESUME} | S        | now      | As charted today.                                                                                  |
| **startedAt**                        | DateTime                                       | S        | E        | When the visit happened. Replaces savedAt for every clinical purpose.                              |
| **receivedAt**                       | DateTime                                       | S        | E        | When the server got it. Audit only.                                                                |
| **note**                             | Text                                           | S        | now      | Free text. No rule reads it.                                                                       |
| **visitStatus**                      | {CURRENT, STRUCK}                              | S        | E        | Striking a visit strikes every chart entry in it. Use it for a visit charted on the wrong patient. |
| **struckAt, struckBy, struckReason** | as on ChartEntry                               | S        | E        | Required when visitStatus is STRUCK.                                                               |

###### Nurse

A member of the nursing staff.

| **Attribute** | **Type and values**          | **Kind** | **Item** | **Definition**                                                                       |
|---------------|------------------------------|----------|----------|--------------------------------------------------------------------------------------|
| **nurseId**   | UUID                         | S        | now      | Identity. Initials are not unique.                                                   |
| **initials**  | String                       | S        | now      | As shown on the chart.                                                               |
| **team**      | {CITY, PENINSULA, PEDS\_​ONC} | H        | now      | Dated, because the meaning of an old cap_change row depends on the team on that day. |

###### Order

A pharmacy or nursing order as received. The tablet never changes one.

| **Attribute**          | **Type and values**                                            | **Kind** | **Item** | **Definition**                                                                                                 |
|------------------------|----------------------------------------------------------------|----------|----------|----------------------------------------------------------------------------------------------------------------|
| **orderNo**            | String                                                         | S        | now      | RX- or NS- number.                                                                                             |
| **orderKind**          | {THERAPY, CARE}                                                | S        | now      | THERAPY is a drug or fluid. CARE is an instruction such as "dressing every 3 days".                            |
| **therapyCode**        | String, may be empty                                           | S        | now      | Link to Therapy. Empty for CARE.                                                                               |
| **orderText**          | Text                                                           | S        | now      | The order in full.                                                                                             |
| **orderedThroughText** | String                                                         | S        | now      | As pharmacy sends it: "PICC, red". Kept and shown as it stands. It is how the lumen will be filled in October. |
| **startDate**          | Date                                                           | S        | now      | Start of the order.                                                                                            |
| **status**             | {RECEIVED, ACTIVE, COMPLETED, STOPPED}                         | H        | now      | From pharmacy. The two values in v0.3 do not cover the extract.                                                |
| **renewedFrom**        | String, may be empty                                           | S        | now      | Set when an order renews itself. A renewed order is checked like a new one.                                    |
| **careItem**           | {DRESSING, CONNECTOR, PORT\_​NEEDLE, PORT\_​FLUSH}, may be empty | S        | G        | CARE only. October.                                                                                            |
| **intervalDays**       | Integer, may be empty                                          | S        | G        | CARE only. October.                                                                                            |
| **donApprovedOn**      | Date, may be empty                                             | S        | G        | Written approval by the Director of Nursing. Needed only when the order is less often than policy. October.    |

###### Therapy

Lookup. A copy of the pharmacy therapy list, owned by the Pharmacist in Charge.

| **Attribute**      | **Type and values**           | **Kind** | **Item** | **Definition**                                                    |
|--------------------|-------------------------------|----------|----------|-------------------------------------------------------------------|
| **therapyCode**    | String                        | S        | \*       | Key, as on the list.                                              |
| **name**           | String                        | S        | \*       | As on the list.                                                   |
| **accessNeed**     | {CENTRAL, ANY, NOT\_​VASCULAR} | S        | \*       | C, A and "-" on the list.                                         |
| **vesicant**       | Boolean                       | S        | \*       | V on the list.                                                    |
| **doNotInterrupt** | Boolean                       | S        | \*       | True where the remark says "Do not interrupt": MIL and DOB today. |
| **ownLumen**       | Boolean                       | S        | \*       | True for parenteral nutrition, PNC and PNP (policy 11.2).         |

###### TipLocation

Lookup. Places a tip can be, with one yes/no for drugs and a separate yes/no for line-days.

| **Attribute**           | **Type and values** | **Kind** | **Item** | **Definition**                                                                          |
|-------------------------|---------------------|----------|----------|-----------------------------------------------------------------------------------------|
| **code**                | String              | S        | C        | Values in section 5.2.                                                                  |
| **therapyCentral**      | Boolean             | S        | C        | Good enough for a therapy marked C. Signed for by Deborah Papadakis with Aaron Garrett. |
| **surveillanceCentral** | Boolean             | S        | C        | Counts for line-days. Signed for by Mary Day.                                           |

###### CareInterval

Lookup. Table 1 of the policy, as data. October. In June the same five numbers are constants kept in one place in the code.

| **Attribute**      | **Type and values**                              | **Kind** | **Item** | **Definition**                           |
|--------------------|--------------------------------------------------|----------|----------|------------------------------------------|
| **careItem**       | {DRESSING, CONNECTOR, PORT\_​NEEDLE, PORT\_​FLUSH} | S        | G        | What is due.                             |
| **category**       | {TRANSPARENT, GAUZE}, may be empty               | S        | G        | Dressings only.                          |
| **days**           | Integer                                          | S        | G        | 7, 2, 7, 7, 28 under Rev. 6.             |
| **policyRevision** | String                                           | S        | G        | Example: "NUR-VA-210 Rev. 6".            |
| **effectiveFrom**  | Date                                             | S        | G        | A new revision adds rows. Old rows stay. |

###### ChartEntry (abstract)

One thing done or found, at one time, about one device or one lumen. Everything below it in figure 2 is a chart entry.

| **Attribute**          | **Type and values**    | **Kind** | **Item** | **Definition**                                                                                                    |
|------------------------|------------------------|----------|----------|-------------------------------------------------------------------------------------------------------------------|
| **entryId**            | UUID                   | S        | E        | Identity.                                                                                                         |
| **eventAt**            | DateTime, may be empty | S        | E        | When the care was given or the finding made. Not the time it was typed. Empty only when datePrecision is UNKNOWN. |
| **datePrecision**      | {TIME, DATE, UNKNOWN}  | S        | E        | DATE: the day is known, the hour is not. UNKNOWN: the care was done, nobody can say when.                         |
| **receivedAt**         | DateTime               | S        | E        | When the server got it. Audit only. Never used to decide what is current.                                         |
| **performedElsewhere** | String, may be empty   | S        | E        | Hospital, clinic or imaging center that did it. Empty when our nurse did it.                                      |
| **entryStatus**        | {CURRENT, STRUCK}      | S        | E        | STRUCK entries stay readable and every calculation ignores them.                                                  |
| **struckAt**           | DateTime, may be empty | S        | E        | Required when struck.                                                                                             |
| **struckBy**           | Nurse, may be empty    | S        | E        | Required when struck. Shown as initials.                                                                          |
| **struckReason**       | Text, may be empty     | S        | E        | Required when struck.                                                                                             |
| **/sortAt**            | DateTime               | W        | E        | The order in which entries are read. Section 5.1.                                                                 |

###### DressingChange, a kind of ChartEntry

A dressing was put on. On a port it belongs to the needle it covers.

| **Attribute**         | **Type and values**                                     | **Kind** | **Item** | **Definition**                                                                               |
|-----------------------|---------------------------------------------------------|----------|----------|----------------------------------------------------------------------------------------------|
| **cover**             | {TRANSPARENT\_​FILM, SILICONE\_​FILM, GAUZE\_​ONLY, OTHER} | S        | E        | The outer material. OTHER needs text in product.                                             |

… (the rest is in the original file)

## VAD\_model\_v0.4\_workbook.xlsx

[Open the file](output/VAD_model_v0.4_workbook.xlsx) · Excel workbook, 50 KB

**Sheet: Start here**

| Vascular access model v0.4: workbook |   |
|---|---|
| For | Jin Hall and Hassan Reynolds. Goes with the model specification. |
| Status | Draft for sign-off, 14 May 2026. Cases are as at 12:00 on Monday 11 May 2026. |
| Sheet | What it holds |
| Rules | 59 rules, each with its source, who has to sign it, where it lives in the model and when it is released. Yellow marks our judgment. |
| Jin's 14 questions | Answer, what to build, why, and the case that shows it. |
| Line type map | All 26 codes. |
| Dressing list map | The old dressing values. Goes with question 12. |
| Read me | Hassan Reynolds's own instructions, unchanged. |
| Expected | The expected results in his layout, 17 rows. His columns and their order are unchanged. Some columns are wider. |
| Case workings | The fact and entry number behind each expected result. Due dates and states are formulas, and the last column checks them against Expected. |
| April line-days | The count for each patient, beside what the draft formula would give. |
| How to read Expected |   |
| States | They are the names in the model. The tip status follows the device state. |
| Doses left | NONE means no open episode. A number means an episode is open. |
| Line-days | Once per patient, on the first row. The second row is gray. |
| June column | It assumes A, B, C, D, E, F, H and I are in June, and G, J and K are not. Yellow marks a June result that will be wrong. Please do not file those as bugs. |
| Sign-offs | The answers assume our recommendation on D1 to D9 and M1 (section 9 of the specification). These would change if the answer is different: |
| D1 (patent) | C03 red becomes YES if blood return is not required. |
| D3 (moved more than 2 cm) | C04 becomes YES, with a same-day report to the provider. |
| D4 (new reference) | C06 becomes STOP AND CALL if the placement length stays the reference, because 4 cm is then a change of 4. |
| D5 (gauze) | C07 medial dressing becomes 5/8 if gauze under the wings counts as gauze. C08 becomes 5/15 if any film counts as transparent. |
| M1 (line-days) | C05 becomes 12 if a line stops counting when its tip leaves the central veins. |

**Sheet: Rules**

| Rules |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Basis says where the rule comes from: the policy, the nurses in session, or our judgment. Judgments name who signs. |   |   |   |   |   |   |   |   |
| ID | Area | Rule | Basis | Source | Sign-off needed from | Where it lives in the model | Release | Cases that test it |
| R01 | What exists | A device stays IN\_PLACE until it is out of the patient. Taking out a port needle, finishing a drug, or discharging the patient does not end it. | Nurses | Session 1, 00:07:18, K. Padilla; Session 1, 00:09:56, D. Papadakis | - | Device.removedAt, /state | June A | C07, C09 |
| R02 | What exists | What a device is (PICC, port, midline) is fixed at placement. Whether its tip is central is a separate, dated fact and is never worked out from the type. | Nurses + policy | Session 1, 00:11:45, K. Padilla; Session 3, 00:02:25, A. Garrett; NUR-VA-210 11.1, 13.2 | - | catheterKind; TipConfirmation | June A, C | C04, C05, C06 |
| R03 | What exists | Each lumen is its own record. It carries the connector, the flush, the blood return, the alteplase and what is running. | Nurses + policy | Session 1, 00:03:55, L. Barnes; NUR-VA-210 5.1, 6.1, 9.2 | - | Lumen | June A | C02, C03, C05, C10 |
| R04 | What exists | The lumen label is free text. No rule reads a color. | Nurses | Session 1, 00:02:36, K. Padilla | - | Lumen.label | June A | C02, C03, C07 |
| R05 | What exists | One skin site, one dressing. On a port the dressing belongs to the needle, so an unaccessed side has none. | Nurses + policy | Session 1, 00:03:44, K. Padilla; NUR-VA-210 7.2 | - | DressingChange to Device and PortAccess | June E | C07, C09 |
| R06 | What exists | A double port is one device with two lumens. Each side has its own needle, or none. | Nurses | Session 1, 00:08:20 and 00:08:46, K. Padilla | - | ImplantedPort, Lumen, PortAccess | June A, B | C07 |
| R07 | What exists | A catheter exchanged over a wire is a new device with new lumens, linked to the old one. The old one is REMOVED on the same day. The tip and lumen count are taken again. | Nurses + policy | Session 2, 00:07:44 and 00:08:04, L. Barnes; NUR-VA-210 13.2 | - | Device.replaces, removalReason EXCHANGED | June A, F | C08 |
| R08 | What exists | Tubing, filters and subcutaneous sets are outside this model. | Nurses + policy | Session 1, 00:02:20, D. Papadakis; NUR-VA-210 2.1, 2.2 | - | none | - | - |
| R09 | What exists | Family flushes and hookups are not recorded. Dressing, connector and needle changes by a clinic or hospital are, with who and when if known. | Nurses + policy | Session 2, 00:23:56, K. Padilla; NUR-VA-210 3.3, 12.1 | - | ChartEntry.performedElsewhere, datePrecision | June E | C08, C09, C10 |
| R10 | Dates | Count calendar dates in Pacific time, not hours. Care done on day 0 is due on day 7 and is on time until midnight that day. It is late from day 8. The same holds for 2 and 28 days. | Nurses | Session 2, 00:01:14, D. Papadakis | - | DueItem, section 5.5 | June | all |
| R11 | Dates | Care done early restarts the count from the day it was done. Only the item that was changed moves. | Nurses + policy | Session 2, 00:01:33 and 00:01:55, L. Barnes; NUR-VA-210 Table 1 | - | DueItem | June | C03, C12 |
| R12 | Dates | Transparent dressing: 7 days. | Policy | NUR-VA-210 Table 1 | - | CareInterval (constant in June) | June; table G in October | all |
| R13 | Dates | Gauze dressing: 2 days. | Policy | NUR-VA-210 Table 1 | - | CareInterval (constant in June) | June; table G in October | C08 |
| R14 | Dates | Gauze that covers the site counts as gauze even with a film over it. Gauze folded under needle wings with the site visible counts as transparent. A silicone film counts as transparent. | Judgment | Session 2, 00:02:34 to 00:02:58, and 00:20:46, G. Hanson, L. Barnes, K. Padilla. Policy names only two dressings; 2.3 sends the rest to the INS Standards | D. Papadakis (D5) | DressingChange.gauzePosition, /intervalCategory | June E | C07, C08, C11 |
| R15 | Dates | A dressing that is damp, loosened or soiled is due at once, whatever the date. Taping it down does not clear this. Only a new dressing does. | Policy | NUR-VA-210 4.3 | - | SiteCheck.dressingCondition | June D | C12 |
| R16 | Dates | Needleless connector: 7 days, for every lumen in place, used or not. | Policy | NUR-VA-210 5.1, Table 1 | - | ConnectorChange | June H | all |
| R17 | Dates | A connector taken off for any reason is replaced, and that lumen's 7 days restart. The other lumen does not move. | Nurses + policy | NUR-VA-210 5.2; Session 2, 00:02:10, G. Hanson | - | ConnectorChange.reason | June H | C03 |
| R18 | Dates | Port needle, while in: 7 days from insertion. | Nurses + policy | NUR-VA-210 Table 1; Session 2, 00:20:46, K. Padilla | - | PortAccess.eventAt | June B | C07 |
| R19 | Dates | Unaccessed port: flush and lock at 28 days from the last flush and lock or from needle out, whichever is later. Counted for each side of a double port. | Policy, with judgment | NUR-VA-210 Table 1; Session 2, 00:21:36, D. Papadakis. "Each side" is our reading, because each side can be accessed alone (Session 1, 00:08:20, K. Padilla) | D. Papadakis (read-back, page 1) | PortFlush, PortAccess.needleOutAt | June B | C07, C09 |
| R20 | Dates | Measure external length at each dressing change, PICC and midline. | Policy | NUR-VA-210 Table 1, 8.1 | - | CatheterMeasurement | June C | C01 to C06, C08, C11, C12 |
| R21 | Dates | Measure arm circumference at placement or start of service, then if there is swelling or pain. | Policy | NUR-VA-210 Table 1 | - | CatheterMeasurement | June C | - |
| R22 | Dates | A provider order for more frequent care replaces the policy interval for that patient from the date of the order. Where the policy interval is shorter still, the policy interval stays. | Nurses + policy | NUR-VA-210 10.1; Session 3, 00:05:48, D. Papadakis | - | Order.careItem, intervalDays | October G | C11 |
| R23 | Dates | An order for less frequent care has no effect until the Director of Nursing approves it in writing. | Nurses + policy | NUR-VA-210 10.2; Session 2, 00:21:46, D. Papadakis | - | Order.donApprovedOn | October G. In June the constant gives the right date unless such an order has been approved | C09 |
| R24 | Dates | If the date of the last dressing, connector or needle change cannot be established, that care is due at once. | Policy | NUR-VA-210 12.2 | - | ChartEntry.datePrecision UNKNOWN | June E | C10 |
| R25 | Dates | Time in hospital does not stop any clock. | Nurses + policy | NUR-VA-210 12.3; Session 2, 00:23:33, D. Papadakis | - | DueItem | June | C10 |
| R26 | Dates | "Cap" means two things. The model records the needleless connector (clave) and does not record disinfecting caps. | Nurses, with judgment | Session 1, 00:04:48 to 00:06:05, G. Hanson, L. Barnes, K. Padilla; NUR-VA-210 3.2. Not recording disinfecting caps is our judgment: one goes on after every use, so nothing is ever due | D. Papadakis (read-back, page 1) | ConnectorChange | June H | C02, C05 |
| R27 | Dates | Every due date shows what it was worked out from: the entry, its date, the interval and where the interval came from. | Nurses | Session 2, 00:24:40, D. Papadakis | - | DueItem.basis | June | all |
| R28 | Lumen | Flush and check every lumen at every visit, unless a continuous infusion that may not be interrupted is running in it. | Policy | NUR-VA-210 6.1 | - | LumenAssessment | June D | C10 |
| R29 | Lumen | "Not assessed" is a result of its own. It is never read as no, and the last real result and its date are shown beside it. | Nurses | Session 2, 00:03:29 and 00:03:52, G. Hanson | - | LumenAssessment, /lastAssessedState | June D | C07, C09, C10 |
| R30 | Lumen | Flush and blood return are two questions. Together they give one of five states: PATENT, STIFF, NO\_BLOOD\_RETURN, BLOCKED, NOT\_ASSESSED. | Nurses, with judgment | Session 2, 00:05:02, L. Barnes. The order of precedence in section 5.3 is our judgment | - | Lumen./functionState | June D | all |
| R31 | Lumen | Patent means it flushes easily and gives blood. | Judgment | NUR-VA-210 6.1 and 6.4 use the word without defining it. Session 2, 00:04:10 to 00:04:35, G. Hanson and L. Barnes disagreed. INS Standards (by 2.3) look for both | D. Papadakis (D1) | Lumen./functionState | June D | C03 |
| R32 | Declotting | An episode opens when a lumen gives no blood or will not flush. A stiff lumen that still gives blood does not open one. | Nurses + policy | NUR-VA-210 9; Session 2, 00:05:24, L. Barnes | - | OcclusionEpisode | June I | C02, C03, C12 |
| R33 | Declotting | An episode closes when a nurse records that the lumen flushes easily and gives blood, or when the device is out. STIFF does not close it. | Nurses, with judgment | Session 2, 00:06:13, L. Barnes. STIFF not closing it is our judgment | D. Papadakis (D7) | OcclusionEpisode.closedAt | June I | C03, C08, C12 |
| R34 | Declotting | Two alteplase doses at most in one lumen in one episode. A new episode starts again at two. | Nurses + policy | NUR-VA-210 9.2; Session 2, 00:05:53, L. Barnes | - | /dosesLeft | June I | C02, C03 |
| R35 | Declotting | After a second dose with no result, the tablet says call the provider. It still lets the nurse chart what was done. | Policy | NUR-VA-210 9.2 | - | OcclusionEpisode CALL\_PROVIDER | June I | C08 (old catheter) |
| R36 | Tip | External length more than 2 cm away from the reference length is reported to the provider the same day. | Nurses + policy | NUR-VA-210 8.2; Session 2, 00:06:54, D. Papadakis | - | CatheterMeasurement, reportedToProviderAt | June C | C04, C05, C06 |
| R37 | Tip | The reference is the length at placement, not last week's. When the tip is confirmed again after a move, the length that goes with that confirmation becomes the reference. | Policy, with judgment | NUR-VA-210 8.2 gives the first sentence. The second is our judgment from C06, where the provider set 3 cm as the new reference on 4/21 | D. Papadakis (D4) | TipConfirmation.referenceLengthCm | June C | C05, C06 |
| R38 | Tip | A move of more than 2 cm makes the tip UNCONFIRMED until a provider or a film says where it is. | Judgment | Policy is silent. Both nurses held parenteral nutrition on the day of the move in C05 (entry 88262) and C06 (entry 88298) | D. Papadakis (D3) | Device./tipStatus | June C | C04 |
| R39 | Tip | Arm circumference up 3 cm or more from the first reading, with swelling or pain, is reported the same day. | Policy | NUR-VA-210 8.4 | - | CatheterMeasurement | June C | - |
| R40 | Stop and call | A therapy marked C needs a tip that is CENTRAL now. NOT\_CENTRAL and UNCONFIRMED both stop it. | Policy, with judgment | NUR-VA-210 11.1; Session 3, 00:02:37, A. Garrett. Stopping on UNCONFIRMED is our judgment | D. Papadakis (D3) | RunCheck S1 | June C | C04, C05 |
| R41 | Stop and call | A vesicant needs a lumen found PATENT at the same visit, before each dose or bag. | Policy, with judgment | NUR-VA-210 6.4, with the meaning of patent from D1 | D. Papadakis (D1) | RunCheck S2 | June D | C03 |
| R42 | Stop and call | Nothing runs through a BLOCKED lumen. | Policy | NUR-VA-210 9.3 | D. Papadakis (D6) | RunCheck S3 | June D | C02 |
| R43 | Stop and call | Parenteral nutrition runs in a lumen used for nothing else. | Policy | NUR-VA-210 11.2 | D. Papadakis (D6) | RunCheck S4 | June for single-lumen devices; October J for the rest | C04, C05, C06, C08 |
| R44 | Stop and call | A dialysis catheter is not used without a nephrology order. | Policy | NUR-VA-210 2.1 | D. Papadakis (D6) | RunCheck S5 | June A | - |
| R45 | Stop and call | An order that points to a device or lumen that is out stops until it is linked to the new one. | Judgment | Our judgment, from C08: the old PICC had two lumens and the new one has one | D. Papadakis (D6) | RunCheck S6 | June A | C08 |
| R46 | Stop and call | An infusion marked C that is not a vesicant, or any A therapy, may run through a lumen that flushes but gives no blood. The tablet shows the finding and the open episode. | Judgment | Policy is silent. The INS Standards (by 2.3) ask nurses to look into a missing blood return first. We keep the stop for what matters most (Session 3, 00:04:44, G. Hanson) | D. Papadakis (D2) | RunCheck, notice only | June D | - |
| R47 | Stop and call | The check says YES or STOP AND CALL, and why. It does not cancel, hold or change an order, and it does not block charting. | Nurses | Session 3, 00:04:20, D. Papadakis; Session 3, 00:04:40, A. Garrett | - | RunCheck | June | C03, C04, C05 |
| R48 | Stop and call | Late care never stops a drug. | Nurses | Session 3, 00:04:54, D. Papadakis | - | RunCheck | June | C05, C08, C11, C12 |
| R49 | Stop and call | June only, devices with more than one lumen: a vesicant stops if any lumen is not PATENT; one blocked lumen shows a notice and does not stop other drugs. | Judgment | Our judgment. Until item J the tablet cannot tell which lumen an order is for, so it errs toward calling | D. Papadakis (D6) | RunCheck, section 5.6 | June only | C02, C03 |
| R50 | Line-days | Count one per patient per day, however many central lines the patient has. | Policy (NHSN) | NUR-VA-210 15.1, NHSN counting convention | M. Day (M1) | Line-day report | July K | C09 |
| R51 | Line-days | The count is taken at 23:59, for patients on service and not in hospital at that minute. | Policy | NUR-VA-210 15.2, house rule A | - | Patient.serviceStatus history | July K | C10 |
| R52 | Line-days | A line counts from the start of service, not from placement. | Policy | NUR-VA-210 15.3, house rule B | - | Patient.serviceStart | July K | all |
| R53 | Line-days | A port counts whether or not it is accessed. | Policy | NUR-VA-210 15.4, house rule C; Session 3, 00:01:16, M. Day | - | Line-day report | July K | C07, C09 |
| R54 | Line-days | Once a line has been confirmed central it counts until it is removed, even if the tip moves. This is not the pharmacy rule. | Policy (NHSN) | NUR-VA-210 15.1, NHSN Chapter 4. Cited from knowledge of the manual, which was not in the packet | M. Day (M1) | Device./designatedCentralFrom | July K | C05 |
| R55 | Line-days | Midlines and other lines never confirmed central are not counted. | Nurses + policy | Session 3, 00:00:58, M. Day | - | Device./designatedCentralFrom | July K | C11 |
| R56 | Record | What is current is decided by when the care was given, never by when the row arrived. | Nurses + policy | Session 2, 00:22:24 to 00:22:38, G. Hanson, J. Hall; NUR-VA-210 14.1 | - | ChartEntry.eventAt, /sortAt | June E | C12 |
| R57 | Record | A struck entry keeps its time, initials and reason, stays readable, and is ignored by every calculation. It is never deleted. | Nurses + policy | Session 2, 00:22:54, L. Barnes; NUR-VA-210 14.2 | - | ChartEntry.entryStatus | June E | C11 |

… (2 more rows in the original file)

**Sheet: Jin's 14 questions**

| Answers to the fourteen questions in EN-31 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Section numbers refer to the model specification. Rule numbers refer to the sheet Rules. |   |   |   |   |   |   |   |
| No. | Question (EN-31) | Short answer | What to build | Why | Seen in the cases | Rules | Sign-off needed from |
| Q1 | Draft v0.3 sorts lines into CentralLine (PICC, Port, Tunneled) and PeripheralLine (Midline), with isCentral fixed by the class. The pharmacy release check and the line-day count both read isCentral. May we go ahead on that basis? | No. | Remove CentralLine, PeripheralLine and isCentral. Split only into ExternalCatheter and ImplantedPort, which never changes. Keep tip positions as dated entries. Pharmacy reads Device.tipStatus: answer yes only when it is CENTRAL. The line-day count reads Device.designatedCentralFrom. | A catheter can stop being central while it stays the same catheter, and your class cannot change. The two readers also need different answers. Pharmacy needs where the tip is today. NHSN keeps counting a line once it has been central, until it is removed. | C05: the PICC tip has been in the axillary vein since 4/15. Pharmacy must hear no. Mary Day must still count it. C04: the tip is now unconfirmed. C06: it moved and was confirmed central again. | R02, R38, R40, R54 | D. Papadakis (D3, D9); M. Day (M1) |
| Q2 | Is "patent" a yes/no on the line? If not, what are the values, and what do they hang on? | No. Five values, on the lumen. | LumenAssessment stores flush {EASY, STIFF, BLOCKED, NOT\_ASSESSED} and bloodReturn {YES, NO, NOT\_ASSESSED}. Lumen.functionState is worked out: PATENT, STIFF, NO\_BLOOD\_RETURN, BLOCKED or NOT\_ASSESSED (table in section 5.3). | The nurses named four findings and asked for a fifth, not looked. One word for the whole line hides the bad side. The nurses disagreed on whether patent needs blood return, and policy does not define it. We recommend it does. | C02: purple blocked, red fine, and the row says Y. C03: red flushes but gives no blood, with a vesicant ordered through it. | R30, R31, R41 | D. Papadakis (D1, D2) |
| Q3 | "At least every 7 days": is that 168 hours from the time stamp? And the 2-day and 28-day ones? | No. Count calendar dates, for all three. | dueOn = Pacific date of the last change + 7, 2 or 28. DUE\_TODAY all of that date. OVERDUE from the next midnight. Doing it early restarts the count for that item only. | Deborah Papadakis, 22 April: day 7 is the due day and you have all of it. | C01: changed 5/5 at 4:05 pm, due 5/12, all day. | R10, R11 | - |
| Q4 | There are about 41,000 rows with cap\_change = Y since January 2023. May we copy the date of the latest one into lastConnectorChange for each open line at go-live? | No. | For devices in place at go-live, create a ConnectorChange only where both are true. (1) The meaning is certain: the nurse was on Peninsula or Peds/Onc on that date (HR), or the note says clave. (2) The lumen is certain: the device has one lumen, or the note says x2, both, or names the lumen. Skip … | On City, cap means the green disinfecting cap. On Peninsula and Peds/Onc it means the connector. The team belongs to the nurse who charted, not to the patient. Policy 12.2: a date that cannot be established means due at once. | In the extract 28 City rows have cap\_change = Y. 26 say clave. 2 do not (88408 in C05, 88413 in C02), and both would move an overdue connector from 5/5 to 5/12. Entries 88132 and 88442 (C03) changed one lumen only. | R16, R17, R24, R26 | - |
| Q5 | When radiology exchanges a catheter over a wire, may we keep the row and edit the placement date and number of lumens? | No. Close the old record and make a new one. | Old device: removedAt = exchange time, removalReason = EXCHANGED. New device: its own deviceId, lumens, tip confirmation and reference length, with replaces pointing to the old one. Open occlusion episodes close with LUMEN\_GONE. Orders stop until pharmacy continues them and they are linked to the … | It is a different catheter. Editing would carry the old lumens, clots and lengths onto it. Line-days do not change: the patient counts once on the day either way. | C08: double out, single in, 5/8. | R07, R45 | - |
| Q6 | Blood return has Y, N and NA. May we store it as true/false, with NA as false? | No. Three values. | bloodReturn {YES, NO, NOT\_ASSESSED}, with a reason when NOT\_ASSESSED. Show the last real result and its date beside it. Load old NA as NOT\_ASSESSED. On a device with two lumens an old Y or N does not say which lumen, so load it as NOT\_ASSESSED too and let the first visit fill it. | NA means the nurse did not look, usually because the infusion cannot be stopped. As a no it would raise a false alarm. As a yes it would hide a problem. | C10: red runs milrinone. Last looked at 5/5, brisk. | R28, R29 | - |
| Q7 | When a port needle is taken out, do we set the line to INACTIVE? | No. The port stays IN\_PLACE. | Fill needleOutAt on that PortAccess. The side becomes NOT\_ACCESSED. Dressing, connector and needle due dates become NONE for that side, and the 28-day flush starts. ACTIVE and INACTIVE are removed from the model. | The port is in for years. Making the record inactive takes it off the list and the flush is missed. | C07: lateral side last flushed 4/9, due 5/7, now overdue. C09: port flush due 5/1, overdue. | R01, R19 | - |
| Q8 | Line-days for Mary Day: for each day, count the rows where isCentral is true and status is ACTIVE. Correct? | No. | For each date, count 1 for each patient who at 23:59 is ON\_SERVICE (not IN\_HOSPITAL) and has at least one device with designatedCentralFrom on or before that date, placed on or before it, and not yet removed. See section 5.7. | Policy 15 follows NHSN with three house rules. NHSN counts one per patient per day, not one per line. | April, twelve cases: 281. Your formula gives 285, which looks close only because errors cancel: C09 21 too many (two lines), C10 5 too many (hospital nights), C07 22 too few (needle out 4/9). Workings are on the sheet April line-days. | R50 to R55 | M. Day (M1) |
| Q9 | May we store nextDressingDue on the line and update it whenever a nurse saves a visit? | No. Work it out when it is read. | DueItem is calculated from current entries, with its basis: entry, date, interval and source of the interval. If the visit schedule must have a stored copy, rebuild it when an entry arrives, when one is struck, when an order starts or stops, when the policy table changes and when a needle goes in … | A due date moves for reasons other than a saved visit. Deborah Papadakis also wants to see what it was worked out from. | C11: an entry was struck after it was saved. C12: two visits arrived late and out of order. | R27 | - |
| Q10 | When two tablets sync out of order, the last one to arrive wins today. Keep it? And does a struck entry get deleted? | No to both. | Order entries by sortAt, which comes from eventAt. Use receivedAt only for audit. A strike sets entryStatus to STRUCK with time, initials and reason. The entry stays readable and every calculation skips it. | Policy 14.1: record the time care was given. 14.2: a struck entry stays readable. | C12: the 5/4 visit arrived last, at 9:32 on 5/11. By arrival the lumen has no blood return and the dressing is due 5/11. By event the clot was cleared on 5/9. C11: the struck 5/9 entry would move the dressing from 5/10 to 5/12. | R56, R57 | - |
| Q11 | Declotting drug: a counter on the line that stops at 2. Correct? | No. Two per lumen per episode. | Store each AlteplaseDose against its lumen. An OcclusionEpisode opens on NO\_BLOOD\_RETURN or BLOCKED and closes on PATENT or removal. dosesLeft = 2 minus the doses in that episode. At 0 the tablet says call the provider. It does not block charting. | Two on that lumen for that clot. If it opens and clots again later it is a new problem. | C03: red had 2 doses on 3/12 and opened. It clotted again by 5/8 and has had 1. A counter on the line would say 3 of 2. The right answer is 1 left. | R32 to R35 | D. Papadakis (D7) |
| Q12 | GAUZE+TEG is on the dressing list. Is the interval 7 days or 2? | It depends on where the gauze is. 2 if it covers the site, 7 if it is folded under needle wings and the site can be seen. | Drop GAUZE+TEG. Store cover and gauzePosition {NONE, UNDER\_WINGS\_SITE\_VISIBLE, OVER\_SITE}. intervalCategory is worked out. The table is the same whichever way Deborah Papadakis decides. | The interval exists because you cannot see the skin through gauze. The INS Standards make the same distinction. Policy lists only transparent and gauze, so this needs her signature. | C07: under the wings, site visible, due 5/13. C08: over the oozing site, due 5/10. | R12 to R14 | D. Papadakis (D5) |
| Q13 | An order is linked to the line. Is that close enough? | No. A therapy order belongs to a lumen. A care order belongs to a device. | October, item J: add the lumen link. June: keep the link to the device and keep pharmacy's text ("PICC, red") unaltered, show it beside the lumens, and use the cautious check in section 5.6. Ask pharmacy to name the lumen on every order for a device with more than one. | Two drugs on one catheter can have different answers. The lumen is already written in the order, so nothing is lost by linking it in October. | C03: doxorubicin on red must stop, saline on purple may run. C05: cefazolin may run, parenteral nutrition must stop. | R03, R45, R49 | D. Papadakis (D6) |
| Q14 | Copy-forward got the most votes. It fills every field from the last visit and the nurse corrects what changed. Any objection to having it in June? | Yes. Not as described, and it need not use June at all. | July patch, changed: carry forward only what does not change between visits (device, lumen labels, brand, supplies, teaching, visit set-up). Leave findings, measurements and "done" ticks empty and show the last value next to each. Offer one tap for "same as last time" only on fields that are not … | A copied length or blood return is a finding nobody made, and it looks the same as a real one. The nurses' complaint, typing the same thing every visit, is real and this answers most of it. | C04: the length went 1, 1, 1.5, 2, 3, 3, 4. A copied 3 on 5/6 would have hidden the day it passed 2 cm. | R58 | - |

**Sheet: Line type map**

| Every code on the line type pick list, mapped to the new model |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Only devices still in place at go-live are converted. Closed rows stay in the read-only archive under their old code. No code sets tipStatus: that comes from a placement report or a film. |   |   |   |   |   |   |   |   |   |   |
| code | label\_on\_tablet | line\_records\_since\_2023 | last\_used | What the code really is | New class | catheterKind | Lumens | Other values to set | What to do with the open records | Converted by |
| PICC SL | PICC single | 612 | 2026-05-11 | A device | ExternalCatheter | PICC | 1 |   | Convert. | Rule |
| PICC DL | PICC double | 538 | 2026-05-11 | A device | ExternalCatheter | PICC | 2 |   | Convert. Take lumen labels from the notes or the first visit. | Rule |
| PICC TL | PICC triple | 41 | 2026-04-02 | A device | ExternalCatheter | PICC | 3 |   | Convert. Take lumen labels from the notes or the first visit. | Rule |
| PICC GROSH SL | Groshong PICC single | 37 | 2026-03-19 | A device | ExternalCatheter | PICC | 1 | valved = YES; brand = Groshong | Convert. Lock with sodium chloride only (policy 6.3). | Rule |
| PICC POWER | Power PICC | 204 | 2026-05-07 | A device | ExternalCatheter | PICC | Not in the code. Ask | powerInjectable = YES | Convert the kind. Get the lumen count from the placement report. | Rule for kind, hand for lumens |
| PICC-REPLACED | PICC replaced | 58 | 2026-05-08 | An event: exchange | ExternalCatheter | PICC | Not in the code. Ask | New device with replaces = the old PICC. Old PICC: removedAt, removalReason = EXCHANGED | Find the PICC row that came before it and link the two. The placement report gives lumens, tip and length (policy 13.2). | Hand |
| MIDLINE | Midline | 331 | 2026-05-09 | A device | ExternalCatheter | MIDLINE | 1 unless the placement report says 2 |   | Convert. | Rule, check lumens |
| MIDLINE-EX PICC | Midline, ex PICC | 17 | 2026-02-26 | A tip position | ExternalCatheter | PICC, not MIDLINE | As the original PICC | TipConfirmation with the place reported, usually axillary. tipStatus becomes NOT\_CENTRAL | Join to the original PICC record. It is the same catheter. Drugs marked C stop, and it still counts for line-days (R54). | Hand |
| PORT | Port | 290 | 2026-05-01 | A device | ImplantedPort | - | 1 |   | Convert. | Rule |
| PORT ACC | Port accessed | 644 | 2026-05-06 | A state of a port: needle in | ImplantedPort | - | As the port | PortAccess with no needleOutAt, if it is the latest row | Join every PORT, PORT ACC and PORT DEACC row for the same port into one device. | Rule, then check by hand |
| PORT DEACC | Port deaccessed | 583 | 2026-04-30 | A state of a port: needle out | ImplantedPort | - | As the port | needleOutAt on the last PortAccess. PortFlush on the same date if the note says flushed and locked | Join as above. Check that each one gets a flush due date, because these are the ports that fell off the list. | Rule, then check by hand |
| DBL PORT | Double port | 22 | 2026-04-02 | A device | ImplantedPort | - | 2: medial, lateral |   | Convert. Join with PORT ACC and PORT DEACC rows for the same port. | Rule, then check by hand |
| MEDIPORT | Mediport | 71 | 2025-11-14 | A device (product name) | ImplantedPort | - | Not in the code. Ask | brand = Mediport | Convert. | Rule for class, hand for lumens |
| TIVAD | TIVAD | 9 | 2024-08-30 | A device (generic name for a port) | ImplantedPort | - | Not in the code. Ask |   | Convert. Last used August 2024, so there may be none in place. | Rule for class, hand for lumens |
| HICKMAN | Hickman | 88 | 2026-05-10 | A device (product name) | ExternalCatheter | TUNNELED | Not in the code. Ask | brand = Hickman | Convert the kind. | Rule for kind, hand for lumens |
| BROVIAC | Broviac | 46 | 2026-04-28 | A device (product name) | ExternalCatheter | TUNNELED | Not in the code. Ask (usually 1) | brand = Broviac | Convert the kind. | Rule for kind, hand for lumens |
| GROSHONG | Groshong | 19 | 2025-12-09 | A product name that fits more than one device | ExternalCatheter | TUNNELED after checking | Not in the code. Ask | valved = YES; brand = Groshong | Groshong is also made as a PICC, which has its own code. Confirm from the placement report. Lock with sodium chloride only. | Hand |
| HOHN | Hohn | 6 | 2024-03-12 | A device (product name) | ExternalCatheter | NONTUNNELED\_CVC | Not in the code. Ask | brand = Hohn | Convert. Policy 2.1 does not list this kind, so care follows the INS Standards (2.3). | Rule for kind, hand for lumens |
| PERMCATH | Permcath | 11 | 2025-10-21 | A device (product name) | ExternalCatheter | DIALYSIS | Not in the code. Ask (usually 2) | brand = Permcath | Convert. Not used or flushed by us without a nephrology order (policy 2.1). No flush or connector tasks for us. Counts for line-days if its tip is central. | Rule for kind, hand for lumens |
| CVC NOS | Central line, other | 63 | 2026-04-17 | Not known | ExternalCatheter | UNKNOWN until checked | Ask |   | Read the placement report and set the kind. Do not assume the tip is central. Pharmacy hears no until it is confirmed. | Hand |
| PIV | Peripheral IV | 127 | 2026-05-09 | A device | ExternalCatheter | SHORT\_PERIPHERAL | 1 |   | Convert. Tip place: forearm or hand. | Rule |
| EXT DWELL | Extended dwell | 34 | 2026-04-24 | A device | ExternalCatheter | EXTENDED\_DWELL | 1 |   | Convert. Not a midline. Policy 2.1 does not list this kind, so care follows the INS Standards (2.3). | Rule |
| SUBQ | Subcut | 96 | 2026-05-10 | Not a vascular device | none | - | - | none | Outside this model (policy 2.1, NUR-SC-115). It was last used on 5/10, so keep a place to chart subcutaneous infusions before this code is removed. | Not converted |
| CLOTTED | Clotted | 28 | 2026-03-31 | A lumen state | The device it was standing in for | from that device | from that device | LumenAssessment, OcclusionEpisode | Find the real device. The note should say which lumen. If it does not, load nothing and assess at the first visit. | Hand |
| LINE OUT | Line removed | 702 | 2026-05-09 | An event: removal | The device that came out | from that device | from that device | removedAt, removalReason, removedLengthCm, tipCondition | Attach to the device that was removed. If the patient had two, read the note. C09 entry 88406 is the PICC, and the port stays. | Rule if the patient had one device, hand if two |
| OTHER | Other, see note | 149 | 2026-05-06 | Not known | Read the note | Read the note | Ask |   | Review each one that is still in place. Offer UNKNOWN with a required note in the new build so nobody has to pick what is close. | Hand |
| Total |   | 4826 |   | Counts are old rows, not devices: one port can have many. |   |   |   |   |   |   |

**Sheet: Dressing list map**

| The dressing list, mapped to the new model |   |   |   |   |   |
|---|---|---|---|---|---|
| Goes with question 12. GAUZE is on the v0.3 list and did not occur in the extract. The other three did. |   |   |   |   |   |
| Old value | cover | gauzePosition | intervalCategory | Interval | Old rows on open devices |
| TEGADERM | TRANSPARENT\_FILM | NONE | TRANSPARENT | 7 days | Convert. If the note mentions gauze, read it first: a nurse told us in session 2 that he counts gauze under a Tegaderm as a Tegaderm. |
| GAUZE | GAUZE\_ONLY | OVER\_SITE | GAUZE | 2 days | Convert. Not seen in the extract. |
| GAUZE+TEG | TRANSPARENT\_FILM | UNDER\_WINGS\_SITE\_VISIBLE or OVER\_SITE | TRANSPARENT or GAUZE | 7 or 2 days | Cannot be converted by rule. Read the note. If it does not say, use OVER\_SITE (2 days) until the next visit. |
| OTHER | SILICONE\_FILM if the note says so, else OTHER | NONE | TRANSPARENT for silicone film, GAUZE for OTHER | 7 or 2 days | Read the note. C11 is silicone film. Its own order (every 3 days) governs it anyway. |

**Sheet: Read me**

- Expected results for the vascular access model
- Hassan Reynolds, 8 May 2026. Goes with EN-31 section 4.
- As at 12:00 on Monday 11 May 2026. Line-days are for the calendar month of April 2026.
- One row per lumen that the patient has at that moment. Add rows as needed.
- Dates as m/d/yyyy. If something was due before 11 May give the date it was due. If it is due at once and no date applies write NOW. If it does not apply to this line write NONE.
- "May it run" is about this order through this lumen at that moment: YES, or STOP AND CALL, with the reason.
- Line-days: once per patient.

**Sheet: Expected**

| case | line\_ref | device | device state | lumen | lumen state | declot doses left in this episode | dressing due | connector due | port needle due | unaccessed port flush due | order on this lumen | may it run? | reason | April line-days (patient) | June build will get this right? (if no, which column) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C01 | LN-4471 | PICC, single | IN\_PLACE; tip CENTRAL | single | PATENT | NONE | 2026-05-12 | 2026-05-12 | NONE | NONE | RX-20817 Ceftriaxone | YES | Any access is enough. Tip central. Brisk return 5/5. | 24 | YES. April line-days come with item K in the July patch. |
| C02 | LN-4398 | PICC, double | IN\_PLACE; tip CENTRAL | red | PATENT | NONE | 2026-05-12 | 2026-05-05 | NONE | NONE | RX-20655 Daptomycin | YES | Red is brisk (5/5). The blocked purple lumen does not stop a drug on red. Connector overdue: on 5/5 only disinfecting caps were changed (entry 88413). Last clave 4/28. | 30 | NO: order on this lumen (item J, October). The tablet will show the order against the PICC with pharmacy's text "PICC, red". May it run will be right, with a notice that one lumen is blocked. April line-days come with item K in the July patch. |
| C02 | LN-4398 | PICC, double | IN\_PLACE; tip CENTRAL | purple | BLOCKED | 2 | 2026-05-12 | 2026-05-05 | NONE | NONE | NONE | NONE | Nothing is ordered on purple. Cannot flush, no return since 5/5. Episode open, no dose given, alteplase order asked for 5/5. An unused lumen still needs its connector changed. |   | NO: order on this lumen (item J, October). It will show RX-20655 here as well. |
| C03 | LN-4312 | PICC, double | IN\_PLACE; tip CENTRAL | red | NO\_BLOOD\_RETURN | 1 | 2026-05-12 | 2026-05-15 | NONE | NONE | RX-20960 Doxorubicin, 96 h, to start 18:00 on 5/11 | STOP AND CALL | Vesicant. Red flushes easily but gave no blood on 5/8, and still none 120 minutes after one alteplase dose. Second episode on this lumen (first one closed 3/12), so 1 dose left. | 30 | NO: order on this lumen (item J, October). The tablet will show the order against the PICC with pharmacy's text "PICC, red". May it run will be right: STOP AND CALL. April line-days come with item K in the July patch. |
| C03 | LN-4312 | PICC, double | IN\_PLACE; tip CENTRAL | purple | PATENT | NONE | 2026-05-12 | 2026-05-12 | NONE | NONE | RX-20961 Sodium chloride 0.9% | YES | Any access is enough. Purple brisk 5/8. Only the red connector was changed on 5/8, so purple still counts from 5/5. |   | NO: order on this lumen (item J, October). The tablet will show the order against the PICC with pharmacy's text "PICC, purple". May it run will be right. |
| C04 | LN-4420 | PICC, single | IN\_PLACE; tip UNCONFIRMED | single | PATENT | NONE | 2026-05-13 | 2026-05-13 | NONE | NONE | RX-20702 Parenteral nutrition, central | STOP AND CALL | Needs a central tip. External length is 4 cm against 1 cm at placement: 3 cm, over the 2 cm limit since 5/6. Week to week it never moved more than 1 cm. No report to the provider and no film are in the log. | 30 | YES. April line-days come with item K in the July patch. |
| C05 | LN-4459 | PICC, double | IN\_PLACE; tip NOT\_CENTRAL (R axillary vein) | red | PATENT | NONE | 2026-05-12 | 2026-05-05 | NONE | NONE | RX-20790 Cefazolin | YES | Any access is enough, and the provider allowed cefazolin through it on 4/16. Connector overdue: 5/5 says caps, not claves (entry 88408). Last clave 4/28. | 28 | NO: order on this lumen (item J, October). The tablet will show the order against the PICC with pharmacy's text "PICC, red". May it run will be right. April line-days come with item K in the July patch. |
| C05 | LN-4459 | PICC, double | IN\_PLACE; tip NOT\_CENTRAL (R axillary vein) | purple | PATENT | NONE | 2026-05-12 | 2026-05-05 | NONE | NONE | RX-20791 Parenteral nutrition, central | STOP AND CALL | Needs a central tip. Film of 4/15 shows the tip in the R axillary vein. Provider order 4/16: no TPN. The order renewed itself on 5/8 from the one of 4/3. |   | NO: order on this lumen (item J, October). The tablet will show the order against the PICC with pharmacy's text "PICC, purple". May it run will be right: STOP AND CALL. |
| C06 | LN-4477 | PICC, single | IN\_PLACE; tip CENTRAL | single | PATENT | NONE | 2026-05-14 | 2026-05-14 | NONE | NONE | RX-20826 Parenteral nutrition, central | YES | Film of 4/21: tip in lower SVC, and the provider made 3 cm the new reference. Now 4 cm, a change of 1 cm. | 22 | YES. April line-days come with item K in the July patch. |
| C07 | LN-4377 | Port, double | IN\_PLACE; tip CENTRAL | medial | ACCESSED; PATENT | NONE | 2026-05-13 | 2026-05-13 | 2026-05-13 | NONE | RX-20948 Sodium chloride 0.9% | YES | Any access is enough. Needle in 5/6, brisk. Gauze is under the wings with the site visible, so 7 days. | 30 | NO: order on this lumen (item J, October). The tablet will show the order against the port with pharmacy's text "Port, medial". May it run will be right. April line-days come with item K in the July patch. |
| C07 | LN-4377 | Port, double | IN\_PLACE; tip CENTRAL | lateral | NOT\_ACCESSED; NOT\_ASSESSED (last PATENT 4/9/2026) | NONE | NONE | NONE | NONE | 2026-05-07 | NONE | NONE | No needle, so no dressing, connector or needle is due. Last flushed and locked 4/9, and not touched on 5/6. Flush is overdue. |   | NO: order on this lumen (item J, October). It will show RX-20948 here as well. |
| C08 | New record, no LN yet (replaces LN-4379) | PICC, single | IN\_PLACE; tip CENTRAL | single | PATENT | NONE | 2026-05-10 | 2026-05-15 | NONE | NONE | RX-20640 Parenteral nutrition, central | YES | New catheter 5/8, tip at cavoatrial junction, continued after the exchange. Gauze covers the site, so 2 days: overdue. The clot and its two doses went out with the old catheter. Placement report still to be obtained (policy 13.2). | 30 | YES. If item F is dropped, only the link to the old PICC is missing. April line-days come with item K in the July patch. |
| C09 | LN-4481 | Port, single | IN\_PLACE; tip CENTRAL | single | NOT\_ACCESSED; NOT\_ASSESSED (never by us) | NONE | NONE | NONE | NONE | 2026-05-01 | NONE | NONE | PICC LN-4480 came out 5/5, so only the port is left. No drug is active. Flushed 4/3 by the oncology clinic, so overdue. NS-1177 (every 12 weeks) has no approval on file and has no effect. | 21 | YES. April line-days come with item K in the July patch. |
| C10 | LN-4266 | Tunneled catheter, double (Hickman) | IN\_PLACE; tip CENTRAL | red | NOT\_ASSESSED (last PATENT 5/5/2026) | NONE | NOW | NOW | NONE | NONE | RX-20511 Milrinone | YES | Needs a central tip and has one. Not a vesicant. Not assessed because the infusion may not be stopped, and that does not stop it. Hospital dressing and connectors cannot be dated, so both are due at once. | 25 | NO: order on this lumen (item J, October). The tablet will show the order against the Hickman with pharmacy's text "Hickman, red". May it run will be right. April line-days come with item K in the July patch. |
| C10 | LN-4266 | Tunneled catheter, double (Hickman) | IN\_PLACE; tip CENTRAL | white | PATENT | NONE | NOW | NOW | NONE | NONE | NONE | NONE | Nothing is ordered on white. Brisk 5/10. Dates as for red. |   | NO: order on this lumen (item J, October). It will show RX-20511 here as well. |
| C11 | LN-4498 | Midline, single | IN\_PLACE; tip NOT\_CENTRAL (axillary vein) | single | PATENT | NONE | 2026-05-10 | 2026-05-11 | NONE | NONE | RX-20861 Ceftriaxone | YES | Any access is enough, so a midline is fine. Dressing is every 3 days by order NS-1192: last done 5/7, overdue. The 5/9 entry is struck and counts for nothing. Connector last changed 5/4, due today. | 0 | NO: dressing due. It will show 5/14/2026, from the 7-day policy interval (item G, October). Everything else on the row will be right. April line-days come with item K in the July patch. |
| C12 | LN-4507 | PICC, single | IN\_PLACE; tip CENTRAL | single | PATENT | NONE | NOW | 2026-05-16 | NONE | NONE | RX-20889 Ertapenem | YES | Any access is enough. Clot cleared 5/9, brisk 5/10. The 5/4 visit arrived last but happened first. Dressing changed 5/9, but the edge was lifting and was taped down on 5/10, so it is due at once (policy 4.3). | 11 | YES. April line-days come with item K in the July patch. |

**Sheet: Case workings**

| Workings for the twelve cases, as at 12:00 on 5/11/2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The facts behind the sheet Expected, each with its entry number. Load the cases from these facts: several are only in the notes, not in the columns of the old table. Due dates, states and doses left are formulas. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| case | line\_ref | lumen | Tip last confirmed at | on | Source | Good for therapy C? | Reference cm | Latest cm | Entry | Change cm | Tip status | Dressing last changed | Entry | Category | Policy days |
| C01 | LN-4471 | single | Cavoatrial junction | 2026-04-06 | Placement, ECG | Y | 1 | 1 | 5/5, 88418 | 0 | CENTRAL | 2026-05-05 | 88418 | TRANSPARENT | 7 |
| C02 | LN-4398 | red | Lower SVC | 2026-03-16 | Placement, CXR | Y | 2 | 2 | 5/5, 88413 | 0 | CENTRAL | 2026-05-05 | 88413 | TRANSPARENT | 7 |
| C02 | LN-4398 | purple | Lower SVC | 2026-03-16 | Placement, CXR | Y | 2 | 2 | 5/5, 88413 | 0 | CENTRAL | 2026-05-05 | 88413 | TRANSPARENT | 7 |
| C03 | LN-4312 | red | Cavoatrial junction | 2026-02-23 | Placement, fluoroscopy | Y | 0 | 0 | 5/8, 88442 | 0 | CENTRAL | 2026-05-05 | 88401. Not changed 5/8 | TRANSPARENT | 7 |
| C03 | LN-4312 | purple | Cavoatrial junction | 2026-02-23 | Placement, fluoroscopy | Y | 0 | 0 | 5/8, 88442 | 0 | CENTRAL | 2026-05-05 | 88401 | TRANSPARENT | 7 |
| C04 | LN-4420 | single | Cavoatrial junction | 2026-03-24 | Placement, fluoroscopy | Y | 1 | 4 | 5/6, 88425 | 3 | UNCONFIRMED | 2026-05-06 | 88425 | TRANSPARENT | 7 |
| C05 | LN-4459 | red | R axillary vein | 2026-04-15 | Film, read back 4/16, 88274 | N | 8 | 8 | 5/5, 88408 | 0 | NOT\_CENTRAL | 2026-05-05 | 88408 | TRANSPARENT | 7 |
| C05 | LN-4459 | purple | R axillary vein | 2026-04-15 | Film, read back 4/16, 88274 | N | 8 | 8 | 5/5, 88408 | 0 | NOT\_CENTRAL | 2026-05-05 | 88408 | TRANSPARENT | 7 |
| C06 | LN-4477 | single | Lower SVC | 2026-04-21 | Film, 88317. Reference 3 cm by provider | Y | 3 | 4 | 5/7, 88437 | 1 | CENTRAL | 2026-05-07 | 88437 | TRANSPARENT | 7 |
| C07 | LN-4377 | medial | Cavoatrial junction | 2026-01-20 | Placement, fluoroscopy | Y |   |   |   | - | CENTRAL | 2026-05-06 | 88420, gauze under wings, site visible | TRANSPARENT | 7 |
| C07 | LN-4377 | lateral | Cavoatrial junction | 2026-01-20 | Placement, fluoroscopy | Y |   |   |   | - | CENTRAL |   | No needle |   |   |
| C08 | New (replaces LN-4379) | single | Cavoatrial junction | 2026-05-08 | Interventional radiology film, as told in 88444 | Y | 1 | 1 | 5/8, 88444 | 0 | CENTRAL | 2026-05-08 | 88444, done by radiology 1 pm, gauze over site | GAUZE | 2 |
| C09 | LN-4481 | single | SVC | 2023-06-14 | 2023 operative note | Y |   |   |   | - | CENTRAL |   | No needle |   |   |
| C10 | LN-4266 | red | Cavoatrial junction | 2026-01-29 | Placement, fluoroscopy | Y |   |   |   | - | CENTRAL |   | 88456, hospital dressing, no date on it | TRANSPARENT | 7 |
| C10 | LN-4266 | white | Cavoatrial junction | 2026-01-29 | Placement, fluoroscopy | Y |   |   |   | - | CENTRAL |   | 88456, hospital dressing, no date on it | TRANSPARENT | 7 |
| C11 | LN-4498 | single | Axillary vein | 2026-04-15 | Placement | N | 0 | 0 | 5/7, 88432 | 0 | NOT\_CENTRAL | 2026-05-07 | 88432. Not 88449: struck | TRANSPARENT | 7 |
| C12 | LN-4507 | single | Cavoatrial junction | 2026-04-18 | Placement, ECG | Y | 1.5 | 1.5 | 5/10, 88454 | 0 | CENTRAL | 2026-05-09 | 88461. Edge lifting 5/10, 88454 | TRANSPARENT | 7 |

… (more columns in the original file)

**Sheet: April line-days**

| Central line-days, April 2026 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| One per patient per day, at 23:59, on service and not in hospital (policy 15, NHSN). "Draft formula" is the one in question 8, with question 7 answered as v0.3 would. |   |   |   |   |   |   |   |   |   |   |
| case | Start of service | Central line | Confirmed central on | First day counted | Last day counted | Nights in hospital | April line-days | Draft formula | Difference | Note |
| C01 | 2026-04-07 | PICC | 2026-04-06 | 2026-04-07 | 2026-04-30 | 0 | 24 | 24 | 0 |   |
| C02 | 2026-03-17 | PICC | 2026-03-16 | 2026-04-01 | 2026-04-30 | 0 | 30 | 30 | 0 |   |
| C03 | 2026-02-24 | PICC | 2026-02-23 | 2026-04-01 | 2026-04-30 | 0 | 30 | 30 | 0 |   |
| C04 | 2026-03-25 | PICC | 2026-03-24 | 2026-04-01 | 2026-04-30 | 0 | 30 | 30 | 0 | Tip was not in doubt until May. |
| C05 | 2026-04-03 | PICC | 2026-04-02 | 2026-04-03 | 2026-04-30 | 0 | 28 | 28 | 0 | Counts after 4/15 although the tip is no longer central (R54). If Mary Day decides a line stops counting from the day of the film, this is 12. |
| C06 | 2026-04-09 | PICC | 2026-04-08 | 2026-04-09 | 2026-04-30 | 0 | 22 | 22 | 0 |   |
| C07 | 2026-03-12 | Double port | 2026-01-20 | 2026-04-01 | 2026-04-30 | 0 | 30 | 8 | -22 | Counts after the needles came out on 4/9 (house rule C). Draft formula: status INACTIVE from 4/9. |
| C08 | 2026-03-12 | PICC | 2026-03-11 | 2026-04-01 | 2026-04-30 | 0 | 30 | 30 | 0 | Exchange was in May. |
| C09 | 2026-04-10 | PICC and port | 2023-06-14 | 2026-04-10 | 2026-04-30 | 0 | 21 | 42 | 21 | Two central lines, one day per patient. PICC out 5/5. Draft formula counts both. |
| C10 | 2026-02-03 | Hickman | 2026-01-29 | 2026-04-01 | 2026-04-30 | 5 | 25 | 30 | 5 | In hospital at 23:59 on 4/18, 19, 20, 21 and 22. Home 4/23 at 11:00, so 4/23 counts. |
| C11 | 2026-04-16 | Midline |   | - | 2026-04-30 | 0 | 0 | 0 | 0 | Never central. |
| C12 | 2026-04-20 | PICC | 2026-04-18 | 2026-04-20 | 2026-04-30 | 0 | 11 | 11 | 0 |   |
| Total |   |   |   |   |   |   | 281 | 285 | 4 |   |

## VAD\_readback\_for\_nurses.docx

[Open the file](output/VAD_readback_for_nurses.docx) · Word document, 39 KB

For Deborah Papadakis and the field nurses. 14 May 2026. A read-back of the three sessions in April. If we got something wrong, please tell Andrea Hayes before the build starts on Monday, May 18.

##### What we understood

- The line is one thing and each lumen is another. Red can be fine while purple is blocked.

- A port is there until somebody takes it out. Needle out does not mean line out, and it still needs its flush every 28 days.

- A PICC that has slid out is still a PICC. What changed is where the tip is, and that decides which drugs can go through it.

- "I didn't look" is an answer. It is not a no.

- Tuesday to Tuesday. The due day is yours until midnight. If you do it early, the count starts again from that day, and only for what you changed.

- On City "cap" is the green alcohol cap. On Peninsula and Peds/Onc it is the clave. One box was holding both.

- A swapped catheter is a new catheter. Two Cathflo doses is for that clot in that lumen, not for the life of the line.

- Late care is late. It does not stop the antibiotic. Tubing stays on the family's sheet.

##### What will be different for you

| **On the tablet now**                                   | **In the June build**                                                                                                                                                                                                     |
|---------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| One blood return box for the whole line                 | Each lumen has its own: how it flushes (easy, stiff, blocked), whether it gives blood, or not looked at. Slow counts as yes: add a note. You name the lumens. If you put "not looked at", you see when somebody last did. |
| "Cap change"                                            | "Needleless connector (clave)", for each lumen. Green caps are not charted.                                                                                                                                               |
| Port accessed, port deaccessed, nine lines for one port | One port. You chart needle in and needle out for each side. Each side has its own 28 days from its last flush.                                                                                                            |
| You see last week's outside length                      | You see the length at placement beside yours. More than 2 cm off, and it reminds you to call the provider that day.                                                                                                       |
| GAUZE+TEG                                               | It asks where the gauze is: under the wings with the site showing, or over the site.                                                                                                                                      |
| Edge lifting, taped down                                | The dressing shows as due now until it is changed. That is policy today (4.3).                                                                                                                                            |
| The last tablet to sync wins                            | What happened last wins, even if your note goes up a day later. A struck note stays readable and counts for nothing.                                                                                                      |
| Nothing warns you about the drug                        | Once Deborah has signed the list on page 2, the tablet may say STOP AND CALL, with the reason. It cancels nothing. The provider or pharmacist decides.                                                                    |

**The first visit after the change will take longer.** We will ask you to name the lumens, check each one, and tell us when each clave was changed. If nobody knows, policy says change it.

##### What you asked for that is not in June

**Copying the last visit forward** got the most dots, eleven. We recommend it for July, with one change. It will fill in what stays the same: the line, the lumens, supplies, teaching. It will not fill in what you found, measured or did. You will see last time's answer next to an empty box. We had a PICC in the test cases that crept out a little each week, and a copied number would have hidden it. **The supply list** (eight dots) is planned for August. **Photos** need more work on consent and storage, October at the earliest. **Texts to families** would be September or later.

**Until October** the tablet will show the policy date even for a patient whose order says every 3 days. It also cannot tell which lumen a drug is ordered for, so it will show you pharmacy's words, such as "PICC, red". Go by the order.

##### What we need Deborah to decide

Policy does not settle these. The build can start without the answers, but no rule here goes on a tablet until you sign it. Please answer by Friday, May 22 if you can. Number 8 matters most by that date, because if nobody can keep the list we have to change what is built in June.

|     | **Question**                                                                        | **What we recommend, and why**                                                                                                                                                                                                                                        | **Agree, or change to** |
|-----|-------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------|
| 1   | What does "patent" mean?                                                            | Flushes easily **and** gives blood. Before a vesicant, the tablet says stop and call if either is missing. Policy 6.4 says confirm it is patent and does not say how.                                                                                                 |                         |
| 2   | Flushes but gives no blood, and the drug is not a vesicant. Can it run?             | Yes. The tablet shows the problem and that it needs treating, and does not stop the drug. Stops should be few, so that people read them. This is a real choice: the INS Standards ask nurses to look into it before using the lumen, so you may want a stop here too. |                         |
| 3   | The catheter has moved more than 2 cm. What about TPN and other central-only drugs? | Stop and call until the provider or a film says where the tip is. Policy says only to report it. In both test cases where a nurse caught the move, TPN was held that night.                                                                                           |                         |
| 4   | After a film, which length do we compare with?                                      | The length that goes with that film. Otherwise the tablet repeats an old warning and misses a new move.                                                                                                                                                               |                         |
| 5   | Which dressings get 2 days and which get 7?                                         | Gauze over the site: 2 days, even with Tegaderm on top. Gauze under the wings with the site showing: 7. Silicone film: 7. The point is whether you can see the skin.                                                                                                  |                         |
| 6   | Is this the whole list of reasons to say stop and call?                             | Central-only drug, tip not known to be central. Vesicant, lumen not patent. Lumen blocked. TPN sharing a lumen. Dialysis catheter with no nephrology order. Order for a line that is out. Until October, a vesicant also stops if **either** lumen is not patent.     |                         |
| 7   | When has Cathflo worked?                                                            | When it flushes easily and gives blood. If it is still stiff, it is the same clot, and the dose count goes on.                                                                                                                                                        |                         |
| 8   | Who keeps the list of patients with their own intervals until October?              | One named person in the office, who schedules those visits by hand. You would also tell that person about any longer interval you approve, such as a 12-week port flush. Until you sign one, 28 days stands.                                                          |                         |
| 9   | With Aaron Garrett: where does the tip have to be for a central-only drug?          | In the superior or inferior vena cava, where it meets the heart, or in the right atrium. Not under the collarbone or in the arm.                                                                                                                                      |                         |

Signed: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_
