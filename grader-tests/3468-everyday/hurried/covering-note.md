Roger,

The load file, the script and the mapping workbook are ready for Friday. The file passes the script's checks against the 4.2 spec: lengths, required fields, unique IDs, supervisors and authorization links. It hasn't been through a Benchline import, and the script has only been run on Linux, not on PAO-INT01.

**Load file:** 177 people, 174 authorizations, hash total 17877189.
- **People:** 168 existing users and 9 new ones. Six of the existing users are former employees whose logins will close.
- **Authorizations:** 158 are current and 16 have lapsed.
- **Left out:** 11 Benchline logins: 6 agency technicians, 3 shared terminals, the auditor and Benchline support.

**Donna, before March 2** (the full list is on the "For Donna" sheet):
- **Return to service (RTS) withheld:** Marcus King and Carlos Betancourt have the training but no FAA certificate in HR.
- **Already lapsed:** 11 people have at least one lapsed authorization, including Marisol Ospina, the Electrical supervisor.
- **Lapsing February 28:** four people, including you. Your vision exam runs out, which takes your final inspection and RTS authorizations with it. The others are Felicia Álvarez, José Rodríguez (JRODRIGUE2) and Keisha Urrutia, who is on leave.
- **Missing a course:** new hires Devon Valdés (HF-100) and Hugo Gálvez (WHB-213) hold no authorizations.
- **No authorization at all:** 23 others, mostly in the machine shop, special processes and teardown. Rev F has no code specific to their work. If they stamp steps today, Benchline will refuse them on March 2.
- **Agency technicians:** the file carries no authorizations for them, so theirs need entering by hand.
- **Matched by name only:** please confirm eight people whose Benchline badge is blank or not in HR.

**Arthur, to run it:** `python build_pai_file.py FOLDER YYYYMMDD`, with an optional `--out FOLDER`.
- Keep exactly one QF-145-12 matrix in the folder.
- If it stops, it gives the reason, returns exit code 1 and leaves no load file for that date.
- It stops on a new cost center or job code in the 4300–4799 range, or a Benchline login it can't match. New shared logins have to be added to the list at the top of the script.

**Roger, one question:** does a closed login stay in the nightly user export? The export has no open/closed column, so if it does, those six people will be sent as "left" every night. Will the import accept that?

Files are in output/:
- PAI_MIA1_20260213.txt
- build_pai_file.py
- PAI_MIA1_Mapping_20260213.xlsx
