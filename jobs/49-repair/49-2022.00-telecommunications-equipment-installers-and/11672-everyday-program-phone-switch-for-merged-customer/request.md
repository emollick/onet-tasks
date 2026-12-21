**Kapalama Provision Company, Ltd. | Telecommunications work order**

**WO-26-0187: Customer Care / Dispatch feature programming, KPC-HNL-VG01**
Opened: Thu 02/12/2026, 08:47 HST
Requested by: Floyd Harris, Telecommunications Supervisor (fharris@kapalamaprovision.com)
Assigned to: Voice switch technician
Priority: Scheduled
Due: Wed 02/18/2026, 16:00

Order Desk and Customer Service merge into Customer Care on Monday 2/23, and Dispatch gets its own shared line, park slots and paging zone. Write the programming for the voice gateway so the switch does everything on the attached feature request.

Silvia Esposito loads it Saturday 2/21 at 13:00. She will paste what you send and will not be editing it, so it has to go in clean on the first pass.

Hand over three files:

1. `WO-26-0187_change.txt`: the complete command file for the change.
2. `WO-26-0187_backout.txt`: the command file that puts the switch back exactly as it was.
3. `WO-26-0187_test.xlsx`: the test-call sheet Silvia works through before she saves and leaves.

Requirements:

- Program to VS-04 Rev 7. That covers tags, naming, file layout and the test sheet.
- Write against the 02/11 running configuration. The switch is frozen until the load.
- Extensions, keys, classes, timers and group settings are as listed in the feature request. Sharon Nunez has approved them. Do not round them or improve them.
- MAC addresses come from the stock list, by asset tag.
- Customer Service's old numbers must still reach a person during business hours on Monday.
- Nothing outside this order changes. Will Call, Reception and the docks change only where the request says so.

Voicemail boxes, jacks and switch ports are done. Leave them out.

Attachments:
- `WO-26-0187_feature_request.xlsx`
- `KPC-HNL-VG01_running-config_2026-02-11.txt`
- `VS-04_voice_programming_standard_rev7.pdf`
- `phone_stock_2026-02-10.csv`

F. Harris, x4221
