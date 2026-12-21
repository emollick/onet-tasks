Roger,

The load file, the script and the mapping workbook are ready for Friday. I checked the file against PAI 4.2 and found no faults. I also recalculated every authorization with separate code, and all of them matched.

**The file:** 177 people (168 existing logins, 9 new) and 174 authorizations (158 current, 16 lapsed). The hash total is 17877189. Six logins belong to former employees and will close. Eleven of the 179 Benchline logins stay out: six agency, three shared terminals, the auditor and your support login.

**Questions for Roger**
1. Does the import accept status T for a login that is already closed? Your export has no open/closed flag, so the script sends those six every night they are still listed. If the import rejects them, every load after the first will fail.
2. What happens when someone stamps a step that has no authorization code? Rev F has no codes for machining, plating, paint, teardown or auditing, and 21 stamp holders there have no authorizations in the file.

**For Donna** (details on the "For Donna" tab)
- **RTS held back:** Marcus King and Carlos Betancourt have the training but no FAA certificate in HR.
- **Already lapsed:** 11 people have at least one lapsed authorization.
- **Lapsing February 28:** four more are current in this file but will lapse before go-live. They are Felicia Álvarez, José Rodríguez (101489), Keisha Urrutia (on leave) and Donna herself, whose IFN and RTS depend on her vision exam.
- **Matched on name only:** eight logins had a blank or unknown badge. Please confirm each is the right person.
- **Agency technicians:** all six hold stamps, and their authorizations have to be keyed into Benchline by hand.
- **New technicians and inspectors:** five have no stamp number, and the file can't carry one.

**For Arthur**
- **Setup:** the Task Scheduler command is at the top of the script. It assumes the 01:00 exports carry that morning's date; if they carry the day before, use the alternative given there. I tested on Python 3.11, but not on PAO-INT01.
- **When it stops:** it writes no file and lists the reasons. An untagged agency login, an unknown cost center or job code, or a drop of more than 10% from the last file will each stop it. Someone should check the log each morning.
- **Access:** all 18 office logins load as read only, including Arthur's and Thuy's. If either of them administers Benchline, check that access after Friday's load.

Files are in output/:
- PAI_MIA1_20260213.txt
- build_pai.py
- PAI_MIA1_Mapping_Workbook.xlsx
