**From:** Maxine Graham, Director of Engineering, Turkey Creek Data Systems, LLC
**To:** Jacob Greene, Database Architect
**Date:** Thursday, August 13, 2026, 7:40 a.m.
**Subject:** Sheffield recall: trace-forward procedure, CHG-0826-14

Jacob,

Sheffield Breading & Seasoning received a recall notice on Tuesday from its flour mill, and `lot.usp_TraceForward` cannot finish the trace. Tyrone's ticket is attached. Please set your other work aside and take this one through.

I need the following by noon on Friday.

1. **CHG-0826-14.sql.** One deployment script for Carolyn's Friday evening window. It should replace `lot.usp_TraceForward` and add a new procedure, `lot.usp_TraceConsignees`, which returns every shipment of affected product for the same inputs. Other clients use the trace as well, so it must be correct for any tenant, not only for this notice. The desktop client, the printed recall report and `lot.usp_RecallPacket` are not being released with this change and must continue to work as they are.

2. **Sheffield_trace.xlsx.** The complete result for the mill's notice as of the extract: every affected lot with its pounds and the route by which it became affected; every shipment, with customer, BOL, date, lot and pounds; and everything still in house and where it is. Please also show how this differs from the interim list Tyrone sent on Tuesday. Ms. Pruitt will hold product and telephone customers from this workbook.

3. **Cover_note.docx.** No more than two pages, addressed to me. I will forward it to Carolyn and will speak from it when I call Ms. Pruitt on Friday afternoon. Tell me what the trace found, what she must act on first, what she has to decide, how the new procedure works, where it departs from our standard and why, and any limits I should know about.

Sheffield's recall plan governs what counts as affected. The extracts contain every row we hold for this client. You will not have access to KC-SQL02 before the window, so state plainly what you have run, what you ran it on, and what Carolyn must check on the night.

Thank you for giving this your full attention.

Maxine Graham
Director of Engineering
Turkey Creek Data Systems, LLC
Kansas City, Missouri
