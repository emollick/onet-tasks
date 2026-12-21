# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DCU-40\_3.4.0-rc3\_corrections.patch

[Open the file](output/DCU-40_3.4.0-rc3_corrections.patch) · PATCH file, 12 KB

```
DCU-40 release 3.4.0: corrections to candidate 3.4.0-rc3
Proposed build: 3.4.0-rc4. Dated 14 April 2026.

Apply in the rc3 source directory:  patch -p1 < DCU-40_3.4.0-rc3_corrections.patch
                               or:  git apply DCU-40_3.4.0-rc3_corrections.patch

Three files change. Line numbers below are rc3 lines.

door_ctrl.c   Rev 33 to 34
   53, 183, 385  unused door_force_peak removed           Rules 8.4, 8.7, 2.2
   62            widen before multiplying                 Rule 10.8, Dir 4.1   SF-1
   196, 254      parentheses                              Rule 12.1
   269           closing else                             Rule 15.7
   329           macro argument in parentheses            Rule 20.7            SF-2
   441           latch taken inside its own if            Rule 13.5            SF-1
edge_sense.c  Rev 19 to 20
   52            explicit comparison with 0               Rule 14.4
   97            value set for counts 2401 to 3400        Rule 9.1             SF-1
   154 to 160    parameter named as in dcu_api.h          Rule 8.3
nvlog.c       Rev 44 to 45
   117           CRC over bytes 0 to 13                   Rule 12.5
   147, 148      casts                                    Rule 10.3
   173           pointer to const                         Rule 8.13
   202           memmove for overlapping copy             Rule 19.1
   231           increment taken out of the call          Rule 13.3
   311           no call back into dcu_fault_raise()      Rule 17.2            SF-1

dcu_api.h, dcu_hw.h, dcu_main.c and mvb_link.c are deliberately unchanged. A
changed header counts as a change to every unit for rig re-verification, so the
macro DCU_MS_TO_TICKS is made safe where it is used and corrected in 3.4.1.

diff --git a/door_ctrl.c b/door_ctrl.c
index 989dbc8..0b9a53c 100644
--- a/door_ctrl.c
+++ b/door_ctrl.c
@@ -2,9 +2,11 @@
  * Passyunk Motion Controls, Inc.                     Philadelphia, PA
  * DCU-40 Door Control Unit firmware
  *
- * File:     door_ctrl.c     Rev 33      2026-03-10   P. Robertson
+ * File:     door_ctrl.c     Rev 34      2026-04-14   P. Robertson
  * Purpose:  Door sequence, obstruction response and locking for both doors.
  *
+ * 2026-04-14  QA  Rev 34  MISRA corrections for 3.4.0: force scaling in 32 bits,
+ *                         lock time limit, edge trip test; unused peak removed
  * 2026-03-10  PR  Rev 33  lock retry added (PR-1174)
  * 2026-01-22  PR  Rev 32  dwell hold while open is requested
  * 2025-11-03  PR  Rev 31  ported from DCU-32
@@ -50,16 +52,16 @@ typedef struct
 } door_ctx_t;
 
 static door_ctx_t s_door[DCU_DOOR_COUNT];
-uint16_t door_force_peak[DCU_DOOR_COUNT];
 
 /*---------------------------------------------------------------------------
- * Motor current (12-bit counts) to leaf force in 0.1 N
+ * Motor current (12-bit counts) to leaf force in 0.1 N. int is 16 bits on this
+ * part, so counts is widened before the multiplication, not after.
  *---------------------------------------------------------------------------*/
 static uint16_t door_force(uint16_t counts)
 {
     uint32_t scaled;
 
-    scaled = (uint32_t)(counts * FORCE_GAIN);
+    scaled = (uint32_t)counts * FORCE_GAIN;
     scaled = scaled / FORCE_DIV;
 
     return (uint16_t)scaled;
@@ -179,11 +181,6 @@ static void door_read_inputs(uint8_t door)
 
     s_door[door].lock_made = ((HW_DI & lock_bit) != 0U);
     s_door[door].force_dn  = door_force(counts & HW_ADC_MASK);
-
-    if (s_door[door].force_dn > door_force_peak[door])
-    {
-        door_force_peak[door] = s_door[door].force_dn;
-    }
 }
 
 /*---------------------------------------------------------------------------
@@ -193,7 +190,7 @@ static uint16_t door_ramp(uint16_t speed, uint16_t target)
 {
     uint16_t next = target;
 
-    if (speed + SPEED_STEP < target)
+    if ((speed + SPEED_STEP) < target)
     {
         next = speed + SPEED_STEP;
     }
@@ -251,7 +248,7 @@ static void door_step_opening(uint8_t door)
     }
     else
     {
-        if (s_door[door].pos_mm + POS_SLOW_MM > POS_OPEN_MM)
+        if ((s_door[door].pos_mm + POS_SLOW_MM) > POS_OPEN_MM)
         {
             target = SPEED_CREEP;
         }
@@ -271,6 +268,10 @@ static void door_step_open(uint8_t door)
         (void)edge_take_trip(door);     /* start the chime with an empty latch */
         door_enter(door, DOOR_WARN);
     }
+    else
+    {
+        /* dwell timer still running */
+    }
 }
 
 static void door_step_warn(uint8_t door)
@@ -325,8 +326,9 @@ static void door_step_locking(uint8_t door)
 {
     uint16_t limit;
 
-    /* allow each retry a little longer than the last */
-    limit = DCU_MS_TO_TICKS(LOCK_CONFIRM_MS + (s_door[door].retry * LOCK_RETRY_MS));
+    /* Allow each retry a little longer than the last: 200, 250, 300 ms. The
+     * argument has its own parentheses because the macro does not add them. */
+    limit = DCU_MS_TO_TICKS((LOCK_CONFIRM_MS + (s_door[door].retry * LOCK_RETRY_MS)));
 
     if (s_door[door].lock_made)
     {
@@ -382,7 +384,6 @@ void door_init(void)
         s_door[door].reversals = 0U;
         s_door[door].lock_made = false;
         s_door[door].open_req  = false;
-        door_force_peak[door]  = 0U;
         door_motor(door, 0U, true);
         door_lock(door, true);
     }
@@ -437,10 +438,14 @@ void door_tick(void)
                 break;
         }
 
-        /* corvex-suppress-next 13.5 */
-        if ((s_door[door].phase == DOOR_CLOSING) && edge_take_trip(door))
+        /* Take the trip latch only while closing. Taking it in any other phase
+         * would lose a strip pressed during the chime. */
+        if (s_door[door].phase == DOOR_CLOSING)
         {
-            door_reverse(door);
+            if (edge_take_trip(door))
+            {
+                door_reverse(door);
+            }
         }
     }
 
diff --git a/edge_sense.c b/edge_sense.c
index fe7f9f5..841ccd6 100644
--- a/edge_sense.c
+++ b/edge_sense.c
@@ -2,7 +2,7 @@
  * Passyunk Motion Controls, Inc.                     Philadelphia, PA
  * DCU-40 Door Control Unit firmware
  *
- * File:     edge_sense.c    Rev 19      2026-03-02   P. Robertson
+ * File:     edge_sense.c    Rev 20      2026-04-14   P. Robertson
  * Purpose:  Sensitive edge strips, two per door. Each strip ends in an 8k2
  *           resistor and is read through an 8k2 pull-up, so a healthy strip
  *           that nobody is touching reads close to mid scale.
@@ -11,6 +11,9 @@
  * latched until the door controller takes it with edge_take_trip(). The door
  * controller empties the latch when the chime starts, so a strip pressed
  * during the chime still stops the door when it begins to close.
+ *
+ * 2026-04-14  QA  Rev 20  MISRA corrections for 3.4.0: counts between clear and
+ *                         broken are now classed as a fault (no value before)
  *---------------------------------------------------------------------------*/
 #include "dcu_hw.h"
 #include "dcu_api.h"
@@ -49,7 +52,7 @@ static uint16_t edge_convert(uint16_t chan)
 
     while ((polls < EDGE_ADC_POLL_MAX) && (!done))
     {
-        if (HW_ADC_STAT & HW_ADC_DONE)
+        if ((HW_ADC_STAT & HW_ADC_DONE) != 0U)
         {
             raw  = HW_ADC_BUF & HW_ADC_MASK;
             done = true;
@@ -93,7 +96,9 @@ static edge_state_t edge_classify(uint16_t counts)
     }
     else
     {
-        /* 2401 to 3400 is not used by the 8k2 strip */
+        /* 2401 to 3400: neither clear nor broken, so treat as pressed. A fault
+         * trips the latch in edge_tick() in the same way as a press. */
+        state = EDGE_FAULT;
     }
 
     return state;
@@ -151,13 +156,13 @@ void edge_tick(void)
 /*---------------------------------------------------------------------------
  * Last state of one strip. An unknown door or strip reads as a fault.
  *---------------------------------------------------------------------------*/
-edge_state_t edge_read(uint8_t door, uint8_t leaf)
+edge_state_t edge_read(uint8_t door, uint8_t strip)
 {
     edge_state_t state = EDGE_FAULT;
 
-    if ((door < DCU_DOOR_COUNT) && (leaf < DCU_STRIP_COUNT))
+    if ((door < DCU_DOOR_COUNT) && (strip < DCU_STRIP_COUNT))
     {
-        state = s_edge_state[door][leaf];
+        state = s_edge_state[door][strip];
     }
 
     return state;
diff --git a/nvlog.c b/nvlog.c
index 2854dc8..62ca45a 100644
--- a/nvlog.c
+++ b/nvlog.c
@@ -2,9 +2,12 @@
  * Passyunk Motion Controls, Inc.                     Philadelphia, PA
  * DCU-40 Door Control Unit firmware
  *
- * File:     nvlog.c         Rev 44      2026-03-31   P. Robertson
+ * File:     nvlog.c         Rev 45      2026-04-14   P. Robertson
  * Purpose:  Event log in serial FRAM, with a working copy in RAM.
  *
+ * 2026-04-14  QA  Rev 45  MISRA corrections for 3.4.0: CRC covers bytes 0 to 13
+ *                         again, memmove for the shift, no recursion on a
+ *                         failed write
  * 2026-03-31  PR  Rev 44  oldest event dropped when full, was stop-on-full
  *                         (PR-1187)
  * 2026-03-27  PR  Rev 43  memcpy result, loop bounds tidied
@@ -33,6 +36,7 @@
 #define NVLOG_ADDR_RECS    (16U)
 
 #define NVLOG_REC_LEN      (16U)
+#define NVLOG_CRC_LEN      (14U)       /* bytes 0 to 13 are covered by the CRC */
 #define NVLOG_DEPTH        (64U)
 #define NVLOG_SPARE        (0xFFU)
 
@@ -114,7 +118,7 @@ static uint16_t nvlog_crc(const uint8_t rec[NVLOG_REC_LEN])
     uint16_t i;
     uint16_t shift;
 
-    for (i = 0U; i < sizeof(rec); i++)
+    for (i = 0U; i < NVLOG_CRC_LEN; i++)
     {
         crc ^= (uint16_t)((uint16_t)rec[i] << 8U);
 
@@ -144,8 +148,8 @@ static void nvlog_pack(uint8_t rec[NVLOG_REC_LEN], uint8_t code, uint16_t param)
 
     rec[0]  = code;
     rec[1]  = (uint8_t)(s_log_seq & 0xFFU);
-    rec[2]  = param >> 8U;
-    rec[3]  = param & 0xFFU;
+    rec[2]  = (uint8_t)(param >> 8U);
+    rec[3]  = (uint8_t)(param & 0xFFU);
     rec[4]  = (uint8_t)(now >> 24U);
     rec[5]  = (uint8_t)((now >> 16U) & 0xFFU);
     rec[6]  = (uint8_t)((now >> 8U) & 0xFFU);
@@ -170,7 +174,7 @@ static uint16_t nvlog_slot_addr(uint16_t slot)
 /*---------------------------------------------------------------------------
  * Put one record in a slot, in RAM and in FRAM
  *---------------------------------------------------------------------------*/
-static bool nvlog_store(uint16_t slot, uint8_t rec[NVLOG_REC_LEN])
+static bool nvlog_store(uint16_t slot, const uint8_t rec[NVLOG_REC_LEN])
 {
     uint16_t addr = nvlog_slot_addr(slot);
     uint16_t i;
@@ -199,7 +203,7 @@ static bool nvlog_drop_oldest(void)
     bool     ok = true;
     bool     done;
 
-    (void)memcpy(&s_log[0], &s_log[1], sizeof(s_log) - sizeof(s_log[0]));
+    (void)memmove(&s_log[0], &s_log[1], sizeof(s_log) - sizeof(s_log[0]));
     s_log_count = NVLOG_DEPTH - 1U;
 
     for (slot = 0U; slot < s_log_count; slot++)
@@ -228,7 +232,7 @@ static bool nvlog_load(uint16_t slot)
 
     for (i = 0U; i < NVLOG_REC_LEN; i++)
     {
-        done = fram_read(addr++, &s_log[slot][i]);
+        done = fram_read(addr + i, &s_log[slot][i]);
         ok   = ok && done;
     }
 
@@ -286,7 +290,9 @@ void nvlog_init(void)
 }
 
 /*---------------------------------------------------------------------------
- * Add one event. Returns false if it could not be stored.
+ * Add one event. Returns false if it could not be stored. A failed write sets
+ * the NVM fault bit here and is not logged: dcu_fault_raise() calls this
+ * function, so calling it from here would recurse for as long as FRAM fails.
  *---------------------------------------------------------------------------*/
 bool nvlog_append(uint8_t code, uint16_t param)
 {
@@ -308,7 +314,7 @@ bool nvlog_append(uint8_t code, uint16_t param)
 
     if ((!ok_drop) || (!ok_rec) || (!ok_count))
     {
-        dcu_fault_raise(DCU_FLT_NVM);
+        g_fault_bits |= (uint16_t)((uint16_t)1U << DCU_FLT_NVM);
     }
 
     return (ok_drop && ok_rec && ok_count);
```

## DCU-40\_3.4.0\_compliance\_report.docx

[Open the file](output/DCU-40_3.4.0_compliance_report.docx) · Word document, 41 KB

**To:** Carol Tesfaye, Laurel Ridge Car Company **Cc:** Steven Patel, Latoya Jones  
**From:** Software Quality Assurance, Passyunk Motion Controls **Date:** April 14, 2026

#### 1. The answer

- **3.4.0-rc3 does not comply with MISRA C:2012.** "Compliant with deviations" is not correct. Three Mandatory guidelines are violated, and no one can sign a deviation for those. Eighteen Required guidelines also have violations that no valid deviation covers. Four of the defects stop a safety function from meeting LRC-SQP-207, Annex A.

- **The attached patch corrects all four, and everything Mandatory.** Nine places in two other files remain. They cannot affect a safety function and can wait for 3.4.1 under six time-limited deviations, drafted for your signature.

- **May 1 holds.** The corrected build, 3.4.0-rc4, can be delivered on May 1 with a submission you can sign. That uses every free rig day, with none to spare (section 5). Keep the crew booked.

- **The 22 cars in service probably have two of the safety defects now,** in 3.3.2. That should not wait for May 1 (section 2).

#### 2. Cars in service now

The register says the force calculation (DR-03) has been in the code since 3.1 and the edge strip code (DR-04) since 3.0. If so, on 3.3.2 a door that is closing may not reverse when the leaf force goes above 204.8 N, and may ignore a damaged edge strip. We do not have the 3.3.2 source, so this is not confirmed. You and Steven signed both records, but the evidence in them is wrong. DR-03 says int is 32 bits; on this processor it is 16. DR-04 says the strip readings in question never occur; a worn or breaking strip can give them.

Steven should confirm from the 3.3.2 source on April 15. Your safety people then need to decide whether those cars run as they are until they are loaded. We recommend loading the cars in service before new cars 23 to 30.

#### 3. What has to change before delivery

[TABLE]

Section 7.5 requires the first four to be corrected. The patch also clears the smaller Required violations in the same three files, because rig time does not depend on how much of a file changes. They are listed at the top of the patch.

#### 4. What can wait for 3.4.1 (July 17)

[TABLE]

These are in dcu_main.c and mvb_link.c, which went through the rig on rc1 and have not changed since. Correcting them now would add five rig days and move delivery to May 12. Six Advisory violations also stay open. They need no record (7.6) and are in the workbook.

**If you refuse a draft, the date moves.** DR-07 or DR-10: May 4. DR-11 or DR-12: May 11. DR-08 or DR-09, or drafts from both files: May 12.

#### 5. Why May 1 holds

| **Rig work**                                          | **Days** | **Dates**                                                                    |
|-------------------------------------------------------|----------|------------------------------------------------------------------------------|
| nvlog.c (first, because it has never been on the rig) | 2        | Wed April 15, Thu April 16                                                   |
| door_ctrl.c                                           | 4        | Fri April 17, Mon April 20, Tue April 21, Thu April 23 (rig closed April 22) |
| edge_sense.c                                          | 3        | Fri April 24, Mon April 27, Tue April 28                                     |
| System regression                                     | 2        | Wed April 29, Thu April 30                                                   |
| **Total, then delivery**                              | **11**   | **Friday, May 1**                                                            |

Steven's plan of four rig days, ending April 20, tests nvlog.c alone. It leaves the force, strip and lock defects in the release, so you could not accept it under 7.5.

The patch leaves both header files alone on purpose. A changed header sends every unit back to the rig, which takes 16 days and means May 12.

The date depends on the patched source being checked in tonight and on every unit passing first time. One lost rig day means Monday, May 4. Two mean May 7. The greatest risk is nvlog.c: once the log is full, each new event writes 1,026 bytes inside one 5 ms tick, and no one has measured that. **You will know by the evening of April 16.**

#### 6. What each of us has to do

| **Who**      | **What**                                                                                                                                                                                                                                                      | **By**                             |
|--------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------|
| Laurel Ridge | Decide whether the 22 cars stay in service as they are (section 2).                                                                                                                                                                                           | On Steven's answer, April 15       |
| Laurel Ridge | Have your software people comment on door_ctrl.c and edge_sense.c before they go on the rig. nvlog.c starts Wednesday morning, so a later change to it costs two rig days.                                                                                    | Thu April 16                       |
| Laurel Ridge | Sign or refuse DR-07 to DR-12. Section 7.4 needs the drafts by April 17 for a May 1 delivery; you have them today.                                                                                                                                            | Fri April 17                       |
| Laurel Ridge | Download the event log from each of the 22 cars **before** loading it. 3.4.0 may reject or misread the old records. Where a log is full, the first start erases its oldest event. This is our notice under 8.2.                                               | Before loading each car            |
| Laurel Ridge | Confirm that the vehicle takes "closed and locked" from the locked flag, not the door phase. The phase can say locked when the lock switch is open.                                                                                                           | Before loading                     |
| S. Patel     | Check in the patch and build rc4. Sign DR-07 to DR-12. Confirm what 3.3.2 contains. Show how the version number is read from an installed unit (4.2); we found none in the source.                                                                            | Patch tonight; rest April 15 to 17 |
| Passyunk QA  | Run the analyzer on rc4 with the corrected plan and all units together. Update the workbook with the result.                                                                                                                                                  | Overnight; result April 15         |
| L. Jones     | Add rig cases: force at 210, 250 and 290 N; strip at 15k and 33k; strip pressed only during the chime; lock switch held open, timed; full log, timed; log memory disconnected; update from 3.3.2 with a full log. We have assumed these fit the planned days. | Confirm April 15                   |

Tell the depots that some cars may show new edge strip faults after loading. A worn strip that 3.3.2 may have ignored will now stop the door, as Annex A requires.

#### 7. Why the earlier submission missed this

- The analyzer export is for rc2, not rc3, and was made one file at a time, so it could not see faults that cross files.

- Our enforcement plan uses the 2013 edition. Yours is the 2019 edition, which has 14 more guidelines; two of them are violated. The plan also downgraded Rules 9.1, 14.4 and 17.7, which MISRA Compliance:2020 does not allow. It needs a new revision.

- DR-03 and DR-04 should be withdrawn. DR-05 covered 3.3.x only and has expired. DR-06 covers one of the three places it was used for. Two source comments silenced the analyzer without a signed deviation.

#### 8. Statement under LRC-SQP-207, 6.5

**Release candidate 3.4.0-rc3 does not comply.**

3.4.0-rc4 will comply with deviations once the analyzer run on it shows nothing new and DR-07 to DR-12 are signed by both companies. We will send that statement with the delivery. So far the patch has been read, compiled with two PC compilers and run in a 16-bit simulation (results in the workbook). It has not been built with XC16, analyzed or run on the rig.

For Passyunk QA: name \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ signature \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ date \_\_\_\_\_\_\_\_\_\_\_\_

## DCU-40\_3.4.0\_compliance\_workbook.xlsx

[Open the file](output/DCU-40_3.4.0_compliance_workbook.xlsx) · Excel workbook, 36 KB

**Sheet: Read first**

| DCU-40 release 3.4.0: MISRA C:2012 compliance submission |   |
|---|---|
| Passyunk Motion Controls, Software Quality Assurance, for Laurel Ridge Car Company. April 14, 2026. LRC-SQP-207 Rev C, section 6. |   |
| Statement (LRC-SQP-207, 6.5) |   |
| 3.4.0-rc3 | Does not comply. 3 Mandatory and 18 Required guidelines have violations that no valid deviation covers. |
| Proposed build (rc3 plus the patch) | Will comply with deviations once DR-07 to DR-12 are signed by both companies and the analyzer has been run again on the final source. Until then no compliance is claimed for it. |
| Guidelines by level of compliance |   |
| Level | rc3 as it stands  /  proposed build |
| Compliant | 143  /  160 |
| Deviations | 2  /  8 |
| Violations | 25  /  2 |
| Disapplied | 3  /  3 |
| Total | 173  /  173 |
| Analyzer messages, by outcome |   |
| Deviation in force | 39 |
| Violation, corrected in patch | 12 |
| Violation, deviation drafted | 5 |
| Advisory, left open | 1 |
| Not a violation | 5 |
| No longer in source | 4 |
| Total | 66 |
| Violations the analyzer did not report, by outcome |   |
| Violation, corrected in patch | 12 |
| Violation, deviation drafted | 7 |
| Deviation in force | 1 |
| Advisory, left open | 5 |
| Total | 25 entries. N21 to N25 are second guidelines broken by defects already listed. |
| How to read this |   |
| Standard | MISRA C:2012 Third Edition, First Revision (February 2019): 173 guidelines, judged under MISRA Compliance:2020. The supplier plan, PMC-SDP-014 Rev 5, was written to the 2013 edition and has 159. The 14 missing ones are marked Missing in the plan column. |
| Plan categories not accepted | Rule 9.1 (Mandatory, plan says Required), Rule 14.4 (Required, plan disapplies it) and Rule 17.7 (Required, plan says Advisory). A category may be made stricter, never looser. The category applied here is the MISRA one. |
| What was checked, and how | The only analyzer run is on rc2, March 24. Six of the seven files have the same revision and line count in rc3. nvlog.c changed from Rev 41 to Rev 44, so its messages were traced to rc3 by hand and the whole file was read by hand. The analyzer ran one unit at a time, so cross-unit guidelines were … |
| Proposed build column | From reading the patched source and compiling it with gcc and clang, not from an analyzer run. The analyzer run on the patched source is due the night of April 14 and its result must be added before delivery. |
| Line numbers | "rc3" is the source as released to QA. "Proposed" is the same place after the patch. A range means the corrected code covers several lines. |
| SF-1, SF-2, SF-3 | Safety functions in LRC-SQP-207, Annex A. |

**Sheet: Compliance summary**

| Guideline compliance summary |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| One line per guideline, MISRA C:2012 First Revision. Draft deviations are not in force until both companies sign. |   |   |   |   |   |   |   |   |   |
| Guideline | Subject | MISRA category | Category in plan Rev 5 | Category applied | 3.4.0-rc3 as it stands | Proposed build | Deviation records, proposed build | How checked | Remarks |
| Dir 1.1 | Implementation-defined behavior documented and understood | Required | Required | Required | Violations | Compliant |   | Record and manual review | DR-03 documents int as 32 bits. It is 16 bits on this part, and the force calculation depends on it (door\_ctrl.c:62). Compliant once corrected. QR-118 was not supplied; it should state int = 16 bits. |
| Dir 2.1 | All files compile without errors | Required | Required | Required | Compliant | Compliant |   | Build record; compiled with gcc and clang | The build log cited is for rc2. rc3 and the proposed build compile without errors on gcc and clang. The XC16 log of the delivered build is still needed. |
| Dir 3.1 | Code traceable to requirements | Required | Required | Required | Compliant | Compliant |   | Record | By record only: trace matrix TM-40 Rev 9, which was not supplied. |
| Dir 4.1 | Run-time failures minimized | Required | Required | Required | Violations | Compliant |   | Manual review | Force calculation wraps (door\_ctrl.c:62). Unbounded recursion can exhaust the stack (nvlog.c:311). |
| Dir 4.2 | Assembly language documented | Advisory | Advisory | Advisory | Compliant | Compliant |   | Analyzer, rc2 run; nvlog.c read by hand |   |
| Dir 4.3 | Assembly language encapsulated | Required | Required | Required | Compliant | Compliant |   | Analyzer, rc2 run; nvlog.c read by hand |   |
| Dir 4.4 | No commented-out code | Advisory | Advisory | Advisory | Compliant | Compliant |   | Analyzer, rc2 run; nvlog.c read by hand |   |
| Dir 4.5 | Visually ambiguous identifiers in one name space | Advisory | Disapplied | Disapplied | Disapplied | Disapplied |   | Not checked (disapplied) | Advisory, so it may be disapplied. |
| Dir 4.6 | Sized typedefs instead of basic numeric types | Advisory | Advisory | Advisory | Compliant | Compliant |   | Analyzer, rc2 run; nvlog.c read by hand |   |
| Dir 4.7 | Returned error information is tested | Required | Required | Required | Violations | Deviations | DR-09 (draft) | Manual review | Three returned results not tested: dcu\_main.c:30, 104; mvb\_link.c:105. |
| Dir 4.8 | Hide structures not dereferenced in a unit | Advisory | Advisory | Advisory | Compliant | Compliant |   | Analyzer, rc2 run; nvlog.c read by hand |   |
| Dir 4.9 | Function preferred to function-like macro | Advisory | Advisory | Advisory | Deviations | Deviations | DR-02 | Analyzer, rc2 run; nvlog.c read by hand | Two macros. Advisory, and DR-02 is signed. |
| Dir 4.10 | Header included once only | Required | Required | Required | Compliant | Compliant |   | Analyzer, rc2 run; nvlog.c read by hand |   |
| Dir 4.11 | Values passed to library functions checked | Required | Required | Required | Compliant | Compliant |   | Analyzer, rc2 run; nvlog.c read by hand; manual review |   |
| Dir 4.12 | No dynamic memory allocation | Required | Required | Required | Compliant | Compliant |   | Analyzer, rc2 run; nvlog.c read by hand |   |
| Dir 4.13 | Resource functions called in proper sequence | Advisory | Advisory | Advisory | Compliant | Compliant |   | Manual review |   |
| Dir 4.14 | Validity of values from external sources checked | Required | Missing | Required | Compliant | Compliant |   | Manual review (not in analyzer rule pack) |   |
| Rule 1.1 | Standard C syntax and limits | Required | Required | Required | Compliant | Compliant |   | Analyzer, rc2 run; nvlog.c read by hand |   |
| Rule 1.2 | Language extensions | Advisory | Advisory | Advisory | Compliant | Compliant |   | Analyzer, rc2 run; nvlog.c read by hand |   |
| Rule 1.3 | No undefined or critical unspecified behavior | Required | Required | Required | Violations | Compliant |   | Analyzer, rc2 run; nvlog.c read by hand; manual review | Undefined behavior at edge\_sense.c:99 (value never set) and nvlog.c:202 (overlapping memcpy). |
| Rule 2.1 | Unreachable code | Required | Required | Required | Compliant | Compliant |   | Analyzer, rc2 run; nvlog.c read by hand; manual review |   |
| Rule 2.2 | Dead code | Required | Required | Required | Violations | Compliant |   | Analyzer, rc2 run; nvlog.c read by hand; manual review | door\_force\_peak is updated every tick and never used by any unit (door\_ctrl.c:183-186, 385). Analyzer message 34 under this rule is false. |
| Rule 2.3 | Unused type declarations | Advisory | Advisory | Advisory | Compliant | Compliant |   | Analyzer, rc2 run; nvlog.c read by hand; cross-unit check by hand |   |
| Rule 2.4 | Unused tag declarations | Advisory | Advisory | Advisory | Compliant | Compliant |   | Analyzer, rc2 run; nvlog.c read by hand; cross-unit check by hand |   |
| Rule 2.5 | Unused macro declarations | Advisory | Advisory | Advisory | Compliant | Compliant |   | Analyzer, rc2 run; nvlog.c read by hand; cross-unit check by hand |   |
| Rule 2.6 | Unused labels | Advisory | Advisory | Advisory | Compliant | Compliant |   | Analyzer, rc2 run; nvlog.c read by hand |   |
| Rule 2.7 | Unused parameters | Advisory | Disapplied | Disapplied | Disapplied | Disapplied |   | Not checked (disapplied) | Advisory, so it may be disapplied. |
| Rule 3.1 | Comment markers inside comments | Required | Required | Required | Compliant | Compliant |   | Analyzer, rc2 run; nvlog.c read by hand |   |
| Rule 3.2 | Line splicing in // comments | Required | Required | Required | Compliant | Compliant |   | Analyzer, rc2 run; nvlog.c read by hand |   |
| Rule 4.1 | Octal and hex escapes terminated | Required | Required | Required | Compliant | Compliant |   | Analyzer, rc2 run; nvlog.c read by hand |   |
| Rule 4.2 | Trigraphs | Advisory | Advisory | Advisory | Compliant | Compliant |   | Analyzer, rc2 run; nvlog.c read by hand |   |
| Rule 5.1 | External identifiers distinct | Required | Required | Required | Compliant | Compliant |   | Analyzer, rc2 run; nvlog.c read by hand; cross-unit check by hand |   |
| Rule 5.2 | Same-scope identifiers distinct | Required | Required | Required | Compliant | Compliant |   | Analyzer, rc2 run; nvlog.c read by hand |   |
| Rule 5.3 | Inner identifier hides outer | Required | Required | Required | Compliant | Compliant |   | Analyzer, rc2 run; nvlog.c read by hand |   |
| Rule 5.4 | Macro identifiers distinct | Required | Required | Required | Compliant | Compliant |   | Analyzer, rc2 run; nvlog.c read by hand |   |
| Rule 5.5 | Identifiers distinct from macro names | Required | Required | Required | Compliant | Compliant |   | Analyzer, rc2 run; nvlog.c read by hand |   |
| Rule 5.6 | Typedef name unique | Required | Required | Required | Compliant | Compliant |   | Analyzer, rc2 run; nvlog.c read by hand; cross-unit check by hand |   |
| Rule 5.7 | Tag name unique | Required | Required | Required | Compliant | Compliant |   | Analyzer, rc2 run; nvlog.c read by hand; cross-unit check by hand |   |
| Rule 5.8 | External identifiers unique | Required | Required | Required | Compliant | Compliant |   | Analyzer, rc2 run; nvlog.c read by hand; cross-unit check by hand |   |
| Rule 5.9 | Internal-linkage identifiers unique | Advisory | Advisory | Advisory | Compliant | Compliant |   | Analyzer, rc2 run; nvlog.c read by hand; cross-unit check by hand |   |
| Rule 6.1 | Bit-field types | Required | Required | Required | Compliant | Compliant |   | Analyzer, rc2 run; nvlog.c read by hand |   |
| Rule 6.2 | Single-bit fields not signed | Required | Required | Required | Compliant | Compliant |   | Analyzer, rc2 run; nvlog.c read by hand |   |
| Rule 7.1 | Octal constants | Required | Required | Required | Compliant | Compliant |   | Analyzer, rc2 run; nvlog.c read by hand |   |
| Rule 7.2 | U suffix on unsigned constants | Required | Required | Required | Compliant | Compliant |   | Analyzer, rc2 run; nvlog.c read by hand |   |
| Rule 7.3 | Lower-case l suffix | Required | Required | Required | Compliant | Compliant |   | Analyzer, rc2 run; nvlog.c read by hand |   |
| Rule 7.4 | String literal to non-const pointer | Required | Required | Required | Compliant | Compliant |   | Analyzer, rc2 run; nvlog.c read by hand |   |
| Rule 8.1 | Types stated explicitly | Required | Required | Required | Compliant | Compliant |   | Analyzer, rc2 run; nvlog.c read by hand |   |
| Rule 8.2 | Prototype form, named parameters | Required | Required | Required | Compliant | Compliant |   | Analyzer, rc2 run; nvlog.c read by hand |   |
| Rule 8.3 | Same names and qualifiers in all declarations | Required | Required | Required | Violations | Compliant |   | Analyzer, rc2 run; nvlog.c read by hand; cross-unit check by hand | edge\_sense.c:154. |
| Rule 8.4 | Compatible declaration visible at definition | Required | Required | Required | Violations | Compliant |   | Analyzer, rc2 run; nvlog.c read by hand | door\_ctrl.c:53. |
| Rule 8.5 | External declared once, in one file | Required | Required | Required | Compliant | Compliant |   | Analyzer, rc2 run; nvlog.c read by hand; cross-unit check by hand |   |
| Rule 8.6 | One external definition | Required | Required | Required | Compliant | Compliant |   | Analyzer, rc2 run; nvlog.c read by hand; cross-unit check by hand |   |
| Rule 8.7 | External linkage used in one unit only | Advisory | Advisory | Advisory | Violations | Compliant |   | Analyzer, rc2 run; nvlog.c read by hand; cross-unit check by hand | door\_ctrl.c:53. Found by cross-unit check. |
| Rule 8.8 | static on all internal-linkage declarations | Required | Required | Required | Compliant | Compliant |   | Analyzer, rc2 run; nvlog.c read by hand |   |
| Rule 8.9 | Block scope if used in one function | Advisory | Advisory | Advisory | Violations | Violations | None needed (LRC-SQP-207, 7.6) | Analyzer, rc2 run; nvlog.c read by hand | Five file-scope objects each used in one function. Advisory. Left for 3.4.1. |
| Rule 8.10 | inline functions static | Required | Required | Required | Compliant | Compliant |   | Analyzer, rc2 run; nvlog.c read by hand |   |
| Rule 8.11 | Size stated for external arrays | Advisory | Advisory | Advisory | Compliant | Compliant |   | Analyzer, rc2 run; nvlog.c read by hand |   |

… (116 more rows in the original file)

**Sheet: Analyzer messages**

| Outcome of every analyzer message |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Corvex CSA 7.2.3 export, build 3.4.0-rc2, March 24, 2026. 66 messages. |   |   |   |   |   |   |   |   |   |   |   |   |
| Msg | File | Line in export (rc2) | Line in rc3 | Line in proposed build | Guideline | Category in export | Category applied | Message | Deviation claimed in export | Outcome | Deviation record | Reason or action |
| 1 | dcu\_api.h | 22 | 22 | 22 | Dir 4.9 | Advisory | Advisory | Function-like macro 'DCU\_MS\_TO\_TICKS' defined | DR-02 | Deviation in force | DR-02 | The missing parentheses in this macro are dealt with under message 29. |
| 2 | dcu\_hw.h | 16 | 16 | 16 | Dir 4.9 | Advisory | Advisory | Function-like macro 'HW\_REG16' defined | DR-02 | Deviation in force | DR-02 | One-line register access macro. |
| 3 | dcu\_main.c | 30 | 30 | 30 | Rule 17.7 | Advisory | Required | Return value of 'nvlog\_append' is discarded |   | Violation, deviation drafted | DR-08 | Required in MISRA, not Advisory. A failed log write goes unreported to the caller. |
| 4 | dcu\_main.c | 44 | 44 | 44 | Rule 11.4 | Advisory | Advisory | Conversion between integer '0x0802' and pointer to object | DR-01 | Deviation in force | DR-01 | Register or bus card at a fixed address, as DR-01 describes. |
| 5 | dcu\_main.c | 54 | 54 | 54 | Rule 11.4 | Advisory | Advisory | Conversion between integer '0x0800' and pointer to object | DR-01 | Deviation in force | DR-01 | Register or bus card at a fixed address, as DR-01 describes. |
| 6 | dcu\_main.c | 59 | 59 | 59 | Rule 11.4 | Advisory | Advisory | Conversion between integer '0x0800' and pointer to object | DR-01 | Deviation in force | DR-01 | Register or bus card at a fixed address, as DR-01 describes. |
| 7 | dcu\_main.c | 104 | 104 | 104 | Rule 17.7 | Advisory | Required | Return value of 'nvlog\_append' is discarded |   | Violation, deviation drafted | DR-08 | As message 3. |
| 8 | dcu\_main.c | 106 | 106 | 106 | Rule 14.3 | Required | Required | Controlling expression is invariant (always true) |   | Not a violation |   | Reason: while (true) is the main loop. Rule 14.3 permits an endless loop. |
| 9 | dcu\_main.c | 109 | 109 | 109 | Rule 11.4 | Advisory | Advisory | Conversion between integer '0x0804' and pointer to object | DR-01 | Deviation in force | DR-01 | Register or bus card at a fixed address, as DR-01 describes. |
| 10 | door\_ctrl.c | 53 | 53 | Removed | Rule 8.4 | Required | Required | No visible declaration for external object 'door\_force\_peak' |   | Violation, corrected in patch |   | No other unit uses the object. Removed. |
| 11 | door\_ctrl.c | 62 | 62 | 64 | Rule 10.8 | Required | Required | Composite expression of essential type 'unsigned int' cast to wider type 'unsigned long' | DR-03 | Violation, corrected in patch | DR-03 not accepted | int is 16 bits, so counts x 23 wraps from count 2850 up. 204.8 N and above reads as 0 to 89.5 N. Affects SF-1. |
| 12 | door\_ctrl.c | 70 | 70 | 72 | Rule 11.4 | Advisory | Advisory | Conversion between integer '0x0E00' and pointer to object | DR-01 | Deviation in force | DR-01 | Register or bus card at a fixed address, as DR-01 describes. |
| 13 | door\_ctrl.c | 78 | 78 | 80 | Rule 11.4 | Advisory | Advisory | Conversion between integer '0x0C04' and pointer to object | DR-01 | Deviation in force | DR-01 | Register or bus card at a fixed address, as DR-01 describes. |
| 14 | door\_ctrl.c | 95 | 95 | 97 | Rule 11.4 | Advisory | Advisory | Conversion between integer '0x0C04' and pointer to object | DR-01 | Deviation in force | DR-01 | Register or bus card at a fixed address, as DR-01 describes. |
| 15 | door\_ctrl.c | 99 | 99 | 101 | Rule 11.4 | Advisory | Advisory | Conversion between integer '0x0C00' and pointer to object | DR-01 | Deviation in force | DR-01 | Register or bus card at a fixed address, as DR-01 describes. |
| 16 | door\_ctrl.c | 103 | 103 | 105 | Rule 11.4 | Advisory | Advisory | Conversion between integer '0x0C02' and pointer to object | DR-01 | Deviation in force | DR-01 | Register or bus card at a fixed address, as DR-01 describes. |
| 17 | door\_ctrl.c | 112 | 112 | 114 | Rule 11.4 | Advisory | Advisory | Conversion between integer '0x0E02' and pointer to object | DR-01 | Deviation in force | DR-01 | Register or bus card at a fixed address, as DR-01 describes. |
| 18 | door\_ctrl.c | 129 | 129 | 131 | Rule 11.4 | Advisory | Advisory | Conversion between integer '0x0E02' and pointer to object | DR-01 | Deviation in force | DR-01 | Register or bus card at a fixed address, as DR-01 describes. |
| 19 | door\_ctrl.c | 137 | 137 | 139 | Rule 11.4 | Advisory | Advisory | Conversion between integer '0x0E02' and pointer to object | DR-01 | Deviation in force | DR-01 | Register or bus card at a fixed address, as DR-01 describes. |
| 20 | door\_ctrl.c | 159 | 159 | 161 | Rule 11.4 | Advisory | Advisory | Conversion between integer '0x0E02' and pointer to object | DR-01 | Deviation in force | DR-01 | Register or bus card at a fixed address, as DR-01 describes. |
| 21 | door\_ctrl.c | 169 | 169 | 171 | Rule 11.4 | Advisory | Advisory | Conversion between integer '0x0340' and pointer to object | DR-01 | Deviation in force | DR-01 | Register or bus card at a fixed address, as DR-01 describes. |
| 22 | door\_ctrl.c | 171 | 171 | 173 | Rule 11.4 | Advisory | Advisory | Conversion between integer '0x0360' and pointer to object | DR-01 | Deviation in force | DR-01 | Register or bus card at a fixed address, as DR-01 describes. |
| 23 | door\_ctrl.c | 175 | 175 | 177 | Rule 11.4 | Advisory | Advisory | Conversion between integer '0x0342' and pointer to object | DR-01 | Deviation in force | DR-01 | Register or bus card at a fixed address, as DR-01 describes. |
| 24 | door\_ctrl.c | 177 | 177 | 179 | Rule 11.4 | Advisory | Advisory | Conversion between integer '0x0362' and pointer to object | DR-01 | Deviation in force | DR-01 | Register or bus card at a fixed address, as DR-01 describes. |
| 25 | door\_ctrl.c | 180 | 180 | 182 | Rule 11.4 | Advisory | Advisory | Conversion between integer '0x0E00' and pointer to object | DR-01 | Deviation in force | DR-01 | Register or bus card at a fixed address, as DR-01 describes. |
| 26 | door\_ctrl.c | 196 | 196 | 193 | Rule 12.1 | Advisory | Advisory | Precedence of operators '+' and '&lt;' not made explicit |   | Violation, corrected in patch |   | Parentheses added. |
| 27 | door\_ctrl.c | 254 | 254 | 251 | Rule 12.1 | Advisory | Advisory | Precedence of operators '+' and '&gt;' not made explicit |   | Violation, corrected in patch |   | Parentheses added. |
| 28 | door\_ctrl.c | 269 | 269 | 271-274 | Rule 15.7 | Required | Required | 'if ... else if' construct not terminated with 'else' | DR-05 | Violation, corrected in patch | DR-05 expired | DR-05 covers 3.3.x only and says it is corrected in 3.4.0. Closing else added. |
| 29 | door\_ctrl.c | 329 | 329 | 331 | Rule 20.7 | Required | Required | Expansion of macro parameter 'ms' not enclosed in parentheses |   | Violation, corrected in patch |   | Only the last term is divided by 5, so the first wait is 200 ticks (1.0 s), not 40. Lock fault after 3.15 s against a limit of 1.0 s. Affects SF-2. |
| 30 | door\_ctrl.c | 410 | 410 | 411 | Rule 16.3 | Required | Required | Switch clause 'DOOR\_OPENING' not terminated by 'break' |   | Not a violation |   | Reason: DOOR\_OPENING and DOOR\_REVERSING are two labels on one clause with no statement between them. The clause ends in break. |
| 31 | door\_ctrl.c | 431 | 431 | 432 | Rule 16.3 | Required | Required | Switch clause 'DOOR\_CLOSED\_LOCKED' not terminated by 'break' |   | Not a violation |   | Reason: DOOR\_CLOSED\_LOCKED and DOOR\_FAULTED are two labels on one clause with no statement between them. The clause ends in break. |
| 32 | edge\_sense.c | 31 | 31 | 34 | Rule 8.9 | Advisory | Advisory | Object 's\_edge\_chan' could be defined at block scope |   | Advisory, left open |   | Wiring table kept at the top of the file. No effect on behavior. |
| 33 | edge\_sense.c | 47 | 47 | 50 | Rule 11.4 | Advisory | Advisory | Conversion between integer '0x0324' and pointer to object | DR-01 | Deviation in force | DR-01 | Register or bus card at a fixed address, as DR-01 describes. |
| 34 | edge\_sense.c | 47 | 47 | 50 | Rule 2.2 | Required | Required | Result of expression is not used; statement may be dead code |   | Not a violation |   | Reason: the read of a volatile register has an effect. It clears the converter done flag. |
| 35 | edge\_sense.c | 48 | 48 | 51 | Rule 11.4 | Advisory | Advisory | Conversion between integer '0x0320' and pointer to object | DR-01 | Deviation in force | DR-01 | Register or bus card at a fixed address, as DR-01 describes. |
| 36 | edge\_sense.c | 52 | 52 | 55 | Rule 11.4 | Advisory | Advisory | Conversion between integer '0x0322' and pointer to object | DR-01 | Deviation in force | DR-01 | Register or bus card at a fixed address, as DR-01 describes. |
| 37 | edge\_sense.c | 54 | 54 | 57 | Rule 11.4 | Advisory | Advisory | Conversion between integer '0x0324' and pointer to object | DR-01 | Deviation in force | DR-01 | Register or bus card at a fixed address, as DR-01 describes. |
| 38 | edge\_sense.c | 99 | 99 | 99-104 | Rule 9.1 | Required | Mandatory | Variable 'state' may be read before it is set | DR-04 | Violation, corrected in patch | DR-04 has no effect | True. Counts 2401 to 3400 return a value that was never set. Rule 9.1 is Mandatory and cannot be deviated. Now returns EDGE\_FAULT, which stops the door. Affects SF-1. |
| 39 | edge\_sense.c | 132 | 132 | 137 | Rule 18.1 | Required | Required | Array index may be out of range for 's\_edge\_chan' |   | Not a violation |   | Reason: both indexes are loop counters limited to 0 and 1. The array is 2 by 2. |
| 40 | edge\_sense.c | 154 | 154 | 159 | Rule 8.3 | Required | Required | Parameter name 'leaf' differs from 'strip' in declaration at dcu\_api.h |   | Violation, corrected in patch |   | Definition renamed to match the header. The header is not touched. |
| 41 | mvb\_link.c | 38 | 38 | 38 | Rule 11.4 | Advisory | Advisory | Conversion between integer '0x4100' and pointer to object | DR-01 | Deviation in force | DR-01 | Register or bus card at a fixed address, as DR-01 describes. |
| 42 | mvb\_link.c | 39 | 39 | 39 | Rule 11.4 | Advisory | Advisory | Conversion between integer '0x4110' and pointer to object | DR-01 | Deviation in force | DR-01 | Register or bus card at a fixed address, as DR-01 describes. |
| 43 | mvb\_link.c | 74 | 74 | 74 | Rule 11.4 | Advisory | Advisory | Conversion between integer '0x4002' and pointer to object | DR-01 | Deviation in force | DR-01 | Register or bus card at a fixed address, as DR-01 describes. |
| 44 | mvb\_link.c | 92 | 92 | 92 | Rule 11.4 | Advisory | Advisory | Conversion between integer '0x4000' and pointer to object | DR-01 | Deviation in force | DR-01 | Register or bus card at a fixed address, as DR-01 describes. |
| 45 | mvb\_link.c | 98 | 98 | 98 | Rule 11.4 | Advisory | Advisory | Conversion between integer '0x4002' and pointer to object | DR-01 | Deviation in force | DR-01 | Register or bus card at a fixed address, as DR-01 describes. |
| 46 | mvb\_link.c | 105 | 105 | 105 | Rule 17.7 | Advisory | Required | Return value of 'door\_command' is discarded |   | Violation, deviation drafted | DR-08 | Required in MISRA, not Advisory. A rejected door command goes unreported. |
| 47 | mvb\_link.c | 155 | 155 | 155 | Rule 11.4 | Advisory | Advisory | Conversion between integer '0x4000' and pointer to object | DR-01 | Deviation in force | DR-01 | Register or bus card at a fixed address, as DR-01 describes. |
| 48 | mvb\_link.c | 162 | 162 | 162 | Rule 11.3 | Required | Required | Cast between pointer to 'volatile uint8\_t' and pointer to 'volatile uint16\_t' | DR-06 | Violation, deviation drafted | DR-12 | DR-06 does not cover this. It names one read in mvb\_poll(); this is a write in mvb\_send\_status(). |
| 49 | mvb\_link.c | 163 | 163 | 163 | Rule 11.3 | Required | Required | Cast between pointer to 'volatile uint8\_t' and pointer to 'volatile uint16\_t' | DR-06 | Violation, deviation drafted | DR-12 | As message 48. |
| 50 | mvb\_link.c | 179 | 179 | 179 | Rule 11.4 | Advisory | Advisory | Conversion between integer '0x4002' and pointer to object | DR-01 | Deviation in force | DR-01 | Register or bus card at a fixed address, as DR-01 describes. |
| 51 | nvlog.c | 53 | 55 | 59 | Rule 11.4 | Advisory | Advisory | Conversion between integer '0x0A06' and pointer to object | DR-01 | Deviation in force | DR-01 | Register or bus card at a fixed address, as DR-01 describes. |
| 52 | nvlog.c | 57 | 59 | 63 | Rule 11.4 | Advisory | Advisory | Conversion between integer '0x0A06' and pointer to object | DR-01 | Deviation in force | DR-01 | Register or bus card at a fixed address, as DR-01 describes. |
| 53 | nvlog.c | 66 | 68 | 72 | Rule 11.4 | Advisory | Advisory | Conversion between integer '0x0A00' and pointer to object | DR-01 | Deviation in force | DR-01 | Register or bus card at a fixed address, as DR-01 describes. |
| 54 | nvlog.c | 67 | 69 | 73 | Rule 11.4 | Advisory | Advisory | Conversion between integer '0x0A02' and pointer to object | DR-01 | Deviation in force | DR-01 | Register or bus card at a fixed address, as DR-01 describes. |
| 55 | nvlog.c | 68 | 70 | 74 | Rule 11.4 | Advisory | Advisory | Conversion between integer '0x0A04' and pointer to object | DR-01 | Deviation in force | DR-01 | Register or bus card at a fixed address, as DR-01 describes. |
| 56 | nvlog.c | 77 | 79 | 83 | Rule 11.4 | Advisory | Advisory | Conversion between integer '0x0A00' and pointer to object | DR-01 | Deviation in force | DR-01 | Register or bus card at a fixed address, as DR-01 describes. |
| 57 | nvlog.c | 78 | 80 | 84 | Rule 11.4 | Advisory | Advisory | Conversion between integer '0x0A04' and pointer to object | DR-01 | Deviation in force | DR-01 | Register or bus card at a fixed address, as DR-01 describes. |

… (9 more rows in the original file)

**Sheet: Not reported**

| Violations the analyzer did not report |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Found by reading the source and by cross-unit check. |   |   |   |   |   |   |   |   |   |   |   |
| No. | File | Line in rc3 | Line in proposed build | Guideline | Category applied | What is wrong | Why the analyzer did not report it | Safety function | Outcome | Deviation record | Note |
| N1 | edge\_sense.c | 52 | 55 | Rule 14.4 | Required | Bit test used as a condition without a comparison. | Rule off in the plan |   | Violation, corrected in patch |   |   |
| N2 | mvb\_link.c | 92 | 92 | Rule 14.4 | Required | As above, receive-ready bit. | Rule off in the plan |   | Violation, deviation drafted | DR-11 |   |
| N3 | mvb\_link.c | 155 | 155 | Rule 14.4 | Required | As above, transmit-busy bit. | Rule off in the plan |   | Violation, deviation drafted | DR-11 |   |
| N4 | dcu\_main.c | 84 | 84 | Rule 21.16 | Required | memcmp on two structures. Two padding bytes in each are compared as well. | Rule not in the 2013 rule pack |   | Violation, deviation drafted | DR-10 | Can send an extra status telegram. Cannot miss a change. |
| N5 | nvlog.c | 117 | 121 | Rule 12.5 | Mandatory | sizeof(rec) is the size of a pointer, 2 bytes, not of the record. | Rule not in the 2013 rule pack; line added after the rc2 run |   | Violation, corrected in patch |   | CRC covers bytes 0 and 1 of 14. Corrupt records pass as good. Records written with the full CRC are rejected. |
| N6 | nvlog.c | 202 | 206 | Rule 19.1 | Mandatory | memcpy between overlapping parts of s\_log. | Line added after the rc2 run |   | Violation, corrected in patch |   | Can corrupt the log when the oldest event is dropped. |
| N7 | nvlog.c | 311 | 317 | Rule 17.2 | Required | nvlog\_append calls dcu\_fault\_raise, which calls nvlog\_append again (dcu\_main.c:30). | Needs cross-unit mode, which was off | SF-1 | Violation, corrected in patch |   | If the FRAM stops answering, the unit recurses until the stack is used up. It happens at the next logged event, including an obstruction, before the leaf is sent back. |
| N8 | door\_ctrl.c | 441 | 443-449 | Rule 13.5 | Required | Right-hand side of &amp;&amp; clears the edge trip latch. | Silenced by a comment at line 440; no deviation | SF-1 | Violation, corrected in patch |   | rc3 behaves correctly here. The correction keeps the order: the latch is taken only while closing, so a press during the chime still counts. |
| N9 | dcu\_main.c | 52 | 52 | Rule 10.3 | Required | Result assigned to an 8-bit object without a cast. | Silenced by a comment at line 51; DR-07 is not signed |   | Violation, deviation drafted | DR-07 (revised) | Value is 0 to 100. |
| N10 | mvb\_link.c | 95 | 95 | Rule 11.3 | Required | Life sign read through a 16-bit pointer. | Silenced by a comment at line 94 |   | Deviation in force | DR-06 | DR-06 names this place, so the comment is acceptable. |
| N11 | dcu\_main.c | 30 | 30 | Dir 4.7 | Required | Result of nvlog\_append not tested. | Manual guideline |   | Violation, deviation drafted | DR-09 | Same place as message 3. |
| N12 | dcu\_main.c | 104 | 104 | Dir 4.7 | Required | Result of nvlog\_append not tested. | Manual guideline |   | Violation, deviation drafted | DR-09 | Same place as message 7. |
| N13 | mvb\_link.c | 105 | 105 | Dir 4.7 | Required | Result of door\_command not tested. | Manual guideline |   | Violation, deviation drafted | DR-09 | Same place as message 46. |
| N14 | door\_ctrl.c | 183 | Removed | Rule 2.2 | Required | Lines 183-186 and 385 maintain door\_force\_peak, which nothing uses. | Needs cross-unit mode, which was off |   | Violation, corrected in patch |   | Removed. Check that no rig tool reads this symbol. |
| N15 | door\_ctrl.c | 53 | Removed | Rule 8.7 | Advisory | door\_force\_peak has external linkage but is used in one unit. | Needs cross-unit mode, which was off |   | Violation, corrected in patch |   | Same object as message 10. |
| N16 | dcu\_main.c | 18 | 18 | Rule 8.9 | Advisory | s\_send\_age is used in main\_report() only. | Not reported by the analyzer |   | Advisory, left open |   |   |
| N17 | dcu\_main.c | 20 | 20 | Rule 8.9 | Advisory | s\_last is used in main\_report() only. | Not reported by the analyzer |   | Advisory, left open |   |   |
| N18 | mvb\_link.c | 38 | 38 | Rule 8.9 | Advisory | s\_mvb\_rx is used in mvb\_poll() only. | Not reported by the analyzer |   | Advisory, left open |   |   |
| N19 | mvb\_link.c | 39 | 39 | Rule 8.9 | Advisory | s\_mvb\_tx is used in mvb\_send\_status() only. | Not reported by the analyzer |   | Advisory, left open |   |   |
| N20 | mvb\_link.c | 38 | 38 | Rule 8.13 | Advisory | s\_mvb\_rx is only read, so it could point to const. | Not reported by the analyzer |   | Advisory, left open |   |   |
| N21 | door\_ctrl.c | 62 | 64 | Dir 4.1 | Required | Arithmetic wraps at run time. | Manual guideline | SF-1 | Violation, corrected in patch |   | Same defect as message 11. |
| N22 | door\_ctrl.c | 62 | 64 | Dir 1.1 | Required | Depends on the size of int, which DR-03 documents wrongly. | Manual guideline | SF-1 | Violation, corrected in patch |   | Same defect as message 11. |
| N23 | nvlog.c | 311 | 317 | Dir 4.1 | Required | Stack can be exhausted. | Manual guideline | SF-1 | Violation, corrected in patch |   | Same defect as N7. |
| N24 | edge\_sense.c | 99 | 99-104 | Rule 1.3 | Required | Undefined behavior: value read before it is set. | Not reported under this rule | SF-1 | Violation, corrected in patch |   | Same defect as message 38. |
| N25 | nvlog.c | 202 | 206 | Rule 1.3 | Required | Undefined behavior: overlapping memcpy. | Line added after the rc2 run |   | Violation, corrected in patch |   | Same defect as N6. |

**Sheet: Manual checks**

| Manual and cross-unit checks |   |   |   |
|---|---|---|---|
| Guidelines the plan leaves to QA, those it had switched off or downgraded, the 14 it omits, and those that need all units together. |   |   |   |
| Guideline | What was looked at | Result, rc3 | Result, proposed build |
| Dir 1.1 | Every use of implementation-defined behavior: size of int, enum size, integer to pointer casts, byte order, padding. | door\_ctrl.c:62 relies on a 32-bit int. The rest is sound: addresses are even constants, byte order matches the telegram, shifts are on unsigned values. | Clear |
| Dir 4.1 | Arithmetic range, loop bounds, array bounds, stack use. | door\_ctrl.c:62 wraps. nvlog.c:311 recursion. All polling loops are bounded except the 5 ms timer wait, which the watchdog covers. | Clear. Largest force value is 2943 (294.3 N); it still fits the one-byte telegram field (2943 / 16 = 183). |
| Dir 4.7 | Every call that returns a status. | dcu\_main.c:30, 104; mvb\_link.c:105. All FRAM results in nvlog.c are tested. | Same three places, DR-09. |
| Dir 4.11 | Arguments of memcpy and memcmp. | Sizes match the objects. The overlap at nvlog.c:202 is counted under Rule 19.1. | Clear |
| Dir 4.13 | Order of start, wait and read on the ADC, FRAM and bus card. | Clear | Clear |
| Rule 1.3 | Undefined and critical unspecified behavior. | edge\_sense.c:99; nvlog.c:202. | Clear. The padding compared at dcu\_main.c:84 is handled under Rule 21.16. |
| Rule 2.1 | Code that cannot be reached. | Clear. The default clauses are required by Rule 16.4. | Clear |
| Rule 2.2 | Code with no effect. | door\_ctrl.c:183-186, 385. | Clear |
| Rule 9.1 | Every automatic object, on every path. | edge\_sense.c:99 only. The array rec in nvlog\_append is fully set before it is read. | Clear |
| Rule 13.2 | More than one volatile access or side effect in an expression. | Clear | Clear |
| Rule 18.1 | Every array index. | Clear | Clear |
| Rule 18.6 | Addresses of automatic objects passed to other functions. | Clear. None is stored. | Clear |
| Rule 19.1 | Every copy. | nvlog.c:202. | Clear (memmove) |
| Rule 14.4 | Every if, while and for condition. Off in the plan. | edge\_sense.c:52; mvb\_link.c:92, 155. | mvb\_link.c:92, 155, DR-11. |
| Rule 17.7 | Every discarded result. | dcu\_main.c:30, 104; mvb\_link.c:105. | Same three places, DR-08. |
| Rules 2.3, 2.4, 2.5, 5.1, 5.6 to 5.9, 8.3, 8.5, 8.6 | Compared across all seven files. | edge\_sense.c:154 (Rule 8.3, also message 40). The rest are clear. | Clear |
| Rule 8.7 | Every external object and function, by unit of use. | door\_ctrl.c:53. | Clear |
| Rule 17.2 | Call graph of the whole program. | One cycle: dcu\_fault\_raise and nvlog\_append. | No cycle |
| Dir 4.14 | Values from the vehicle bus, FRAM and inputs. | Clear. Door number and command are checked; the log count is limited to 64. The weak record check is counted under Rule 12.5. | Clear |
| Rule 12.5 | Every sizeof. | nvlog.c:117. | Clear |
| Rules 21.14 to 21.18 | Every &lt;string.h&gt; call. | Rule 21.16 at dcu\_main.c:84. The rest are clear. | dcu\_main.c:84, DR-10. |
| Rules 21.13, 21.19, 21.20, 22.7 to 22.10 | Search for the library functions concerned. | Clear. None is used. | Clear |

**Sheet: Simulation results**

| Simulation of rc3 and the proposed build |   |   |   |
|---|---|---|---|
| The complete program was run on a PC with 16-bit int and 16-bit pointers and simulated inputs. This supports the findings. It does not replace the door rig, the XC16 build or the analyzer run. |   |   |   |
| Area | Test | rc3 | Proposed build |
| SF-1 | Motor current raised during the closing stroke, every count from 1500 to 4095 | Reverses from 2087 (150.0 N) to 2849 (204.7 N). Does not reverse from 2850 (204.8 N) to 4095 (294.3 N). | Reverses from 2087 (150.0 N) to 4095 (294.3 N), in the next tick |
| SF-1 | Edge strip counts 0 to 4095 in steps of 5, while closing | Result between 2401 and 3400 depends on the compiler. With this one it reversed; XC16 may differ. | Clear from 1700 to 2400, reverses everywhere else |
| SF-1 | Strip pressed and released during the chime | Reverses when closing begins | Reverses when closing begins |
| SF-1 | Converter stops answering while closing | Reverses | Reverses |
| SF-1 | FRAM stops answering while closing, then a strip is pressed | Program crashes: stack used up before the leaf is sent back | Leaf returns to fully open; FRAM fault bit set |
| SF-1 | Start-up with the FRAM not answering | Program crashes before the main loop starts | Starts; FRAM fault bit set |
| SF-2 | Lock switch held open | Lock fault 3.15 s after the closed position | Lock fault 0.75 s after the closed position |
| SF-3 | Open command without the zero-speed signal | Stays closed | Stays closed |
| Log | 70 events into a 64-event log | Correct or corrupt depending on how memcpy copies. Worst order: 62 of 64 records wrong. | Last 64 events, in order, in both cases |
| Log | One byte of one stored record changed, then restart | Not detected | Detected; records before it are kept, those after it are dropped, FRAM fault bit set |
| Log | Start with 64 old records whose CRC covers bytes 0 to 13 | All 64 dropped, FRAM fault bit set | Kept, but the start-up event pushes out the oldest |
| Log | FRAM byte writes for one event once the log is full | 1,026 in one 5 ms tick | 1,026 in one 5 ms tick. See Other findings, 1. |
| Whole | 15 s run of both doors opening and closing normally | Reference | Outputs and telegram contents identical to rc3 in every tick |

**Sheet: Other findings**

| Other findings |   |   |   |   |
|---|---|---|---|---|
| Not MISRA violations. Found while reading the source. |   |   |   |   |
| No. | Where | Finding | What to do | Who and when |
| 1 | nvlog.c, nvlog\_drop\_oldest | Once the log is full, every new event rewrites the whole log: 1,026 byte writes inside one 5 ms tick. They have to average under 5 microseconds or the door logic misses ticks. | Measure on the rig with a full log, and again with the FRAM disconnected. If a tick is missed, nvlog.c needs a redesign and May 1 is lost. | Passyunk V&amp;V, before April 17 |
| 2 | nvlog.c, format mark | The record layout has changed (bytes 12-13, and the time stamp in Rev 41) but the format mark has not. Records from 3.3.2 may be rejected or shown with wrong fields. | Download the log from every car before loading. Set a new mark the next time the layout changes. | Laurel Ridge, before loading |
| 3 | mvb\_link.c:168; door\_ctrl.c:376, 430 | The phase byte reads "closed and locked" at power-up before the lock is checked, and goes on reading that if the lock switch opens later. The locked flag (byte 1, bit 0 of each door group) follows the switch correctly. | Confirm that the vehicle uses the locked flag, not the phase byte, for SF-2. LRC-ICD-031 was not supplied. | Laurel Ridge, before loading |
| 4 | door\_ctrl.c:341 | The lock retry (PR-1174) switches on an output that is already on. It may have no effect on the lock. | Firmware to confirm what the retry is meant to do. | Passyunk Firmware, 3.4.1 |
| 5 | All files | No version number appears in the source. LRC-SQP-207, 4.2 requires one that can be read from the installed unit. | Show how it is read. If the source has to change, the affected units go back on the rig. | Passyunk Firmware, April 15 |
| 6 | All files | No record of reviewed compiler warnings (LRC-SQP-207, 5.3) was supplied. gcc warns about three of the rc3 defects by itself: edge\_sense.c:99, nvlog.c:117 and nvlog.c:202. | Attach the reviewed XC16 warning list to the delivery. | Passyunk Firmware, before delivery |

## DCU-40\_3.4.0\_draft\_deviations.docx

[Open the file](output/DCU-40_3.4.0_draft_deviations.docx) · Word document, 40 KB

For the DCU-40 Firmware Deviation Register, PMC-DEV-040. Drafts dated April 14, 2026. Guidelines: MISRA C:2012, First Revision. Line numbers are the same in 3.4.0-rc3 and in the proposed build, because the patch does not change these two files.

All six are time-limited deviations under LRC-SQP-207, 7.3. Each holds for release 3.4.0 only and is not renewed. **None is in force until both signature lines are filled in.**

##### DR-07 Rule 10.3 (Required)

Replaces the draft opened in Rev 8, which asked for a permanent deviation.

[TABLE]

##### DR-08 Rule 17.7 (Required)

[TABLE]

##### DR-09 Dir 4.7 (Required)

Same places as DR-08. Dir 4.7 asks for the result to be tested; Rule 17.7 asks for it to be used.

[TABLE]

##### DR-10 Rule 21.16 (Required)

[TABLE]

##### DR-11 Rule 14.4 (Required)

The enforcement plan disapplied this rule. MISRA Compliance:2020 does not allow that for a Required guideline, so a deviation is needed.

[TABLE]

##### DR-12 Rule 11.3 (Required)

DR-06 does not cover these places. It names the read of the life sign in mvb_poll() only.

[TABLE]

#### Changes needed to records already in the register

These need no signature from Laurel Ridge for 3.4.0. They are for the next revision of PMC-DEV-040.

| **Record**       | **Change**                 | **Why**                                                                                                                                                                                          |
|------------------|----------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| DR-03, Rule 10.8 | Withdraw for all releases  | The evidence says int is 32 bits. On the dsPIC33E with XC16 it is 16. The product wraps from 2850 counts (204.8 N) up. Corrected in the patch.                                                   |
| DR-04, Rule 9.1  | Withdraw for all releases  | Rule 9.1 is Mandatory and cannot be deviated. Counts from 2401 to 3400 can occur with a worn or breaking strip. Corrected in the patch.                                                          |
| DR-05, Rule 15.7 | Close                      | Covered 3.3.x only. Corrected in the patch.                                                                                                                                                      |
| DR-02, Dir 4.9   | Keep, correct the evidence | It says DCU_MS_TO_TICKS is safe because it is one line long. The macro lacks parentheses, which caused the late lock fault. The patch makes its one use safe; correct the macro itself in 3.4.1. |
| DR-01, DR-06     | No change                  | Both are signed and match the source.                                                                                                                                                            |
