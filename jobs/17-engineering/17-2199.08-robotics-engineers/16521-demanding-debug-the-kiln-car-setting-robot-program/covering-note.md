Ms. Crawford,

I have prepared the four corrected program modules, the report (four pages) and the load list. The program has five faults, and all five are corrected. The deck laser and the clamp switch were not the cause.

| What was seen | Cause |
|---|---|
| First course crushed or dropped | The new 8-digit load numbers were rounded. The robot sometimes took a new car for the one before it and used that car's deck height. |
| Empty slots, and the pack at the height gate | Each pack was counted before it was set, so a restart or a clamp alarm skipped a slot. |
| 12B35 out of line | The jaw offset was not turned with the gripper on cross courses. |
| Chipped edges | Since noon on October 2 the jaws have opened before the robot comes to rest. |
| Motion supervision stops | Every pack was entered as 39 kg; a 12B35 pack weighs 92.8 kg. |

**Press:** Correcting the chipped edges costs 0.4 s a pack. I recovered it by removing a needless stop over the take-off table. By calculation the robot needs 17.9 s a pack against the press at 18.5 s.

**Testing:** In a desk simulation the old program reproduced all 21,029 lines of the setting log. The corrected program set the same loads without a fault. It has not run on the robot or passed the controller's own program check. Mr. Vargas's steps cover both, and all four modules must be loaded together.

**For Ms. Ruiz, the 37 cars on the holding track:**
- **Inspect first (10 cars):** 112, 122, 207, 262, 307, 323, 344, 384, 392 and 395. Six have open slots that nobody has recorded as filled. Car 384 has 41 bottom course rejects and is not in the trouble log.
- **Inspect second (12 cars):** all are 12B35 and need your decision below.
- **May go (15 cars):** these have small edge chips only.

Four cars already in the kilns have damaged first courses: 138 and 251 in kiln 1, and 132 and 239 in kiln 2. They should be watched as they come out.

**Needed from you:**
1. Will you have the clamp re-sealed before Wednesday? It is past the limit in the handover notes and is causing the clamp alarms. The program cannot cure that.
2. May car 340 come off the turntable and be finished by hand? Its deck height was read before the bearing job and may no longer be right. If the turntable height is confirmed unchanged within 1 mm, the program will resume at the right pack.
3. Do you accept the 19 mm offset on the 12 cars of 12B35? The drawing allows 6 mm. I suggest they go if a walk-round finds them sound, since 42 loads with the same offset have been fired with no remark about it in the ledger.

Respectfully,
Keoni Griffin

Files are in output/:
- MainSet.mod
- PickPlace.mod
- Recipe.mod
- CommTask.mod
- Cell4_program_report.docx
- Cell4_affected_loads.xlsx
