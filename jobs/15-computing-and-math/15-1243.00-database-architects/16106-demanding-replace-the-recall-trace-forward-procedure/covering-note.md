Maxine,

The script, the workbook and the cover note are ready.

**Please call Ms. Pruitt today rather than Friday afternoon.** Ten affected finished lots (48,740 lb) are still in Sheffield's racks and on the packing stage. None was on Tyrone's interim list, so that list did not put them on hold. At the extract, Line 3 was still running from use bin UB-3, which holds recalled flour. The workbook does not depend on the Friday deployment.

**What the trace found, as of Wednesday 18:00 CT**

| | Lots or loads | Pounds |
|---|---|---|
| Affected finished lots | 118 | 679,282 packed |
| Shipments, to all 21 customers | 162 BOLs | 622,480 |
| Finished lots still in house | 10 | 48,740 |
| Flour still in house | 1 supersack, plus bin UB-3 | 6,000 on the books |

- **Interim list:** of its 90 lots, 36 are affected and have already left, and 54 are not affected. It missed 82 affected lots.
- **Second source of flour:** six supersacks of HW26051S came through a distributor, Kaw Point, and were keyed differently. The old trace could not see them, and three went into UB-3.

**What Ms. Pruitt has to decide:** the main question is clean ticket SAN-2649, which the stock records contradict. I did not count that clean. Thirteen lots (77,975 lb, all shipped) depend on it, but no customer comes off the call list either way. The other three decisions are in the note.

**Before Carolyn runs the script**
- **It has not been compiled or run on SQL Server.** I tested the logic by converting it to PostgreSQL. It matched a separate version of the plan's rules on every supplier lot in the extract. If you have any non-production SQL Server 2016, please have it run there first.
- **Run time on KC-SQL02 is unknown.** This matters most for tenant 3, because the desktop client gives up at 30 seconds.
- **I added a third procedure you did not ask for,** `lot.usp_BuildTrace`. It holds the rules once for the other two.
- **Every client now gets Sheffield's recall rules,** because LotLine holds no rules per client.
- **The printed recall packet will list four feed loads (4,140 lb) that are not affected.** Use the workbook for customer calls.

Anything Line 3 has made from UB-3 or rework bin RWB-2 since the extract is also affected and is not in the workbook. The mill's response form is due today, and sheet 1 has the figures for it.

The output folder already held files with these three names from earlier work. I replaced them, so please use only these versions.

Files are in output/:
- CHG-0826-14.sql
- Sheffield_trace.xlsx
- Cover_note.docx
