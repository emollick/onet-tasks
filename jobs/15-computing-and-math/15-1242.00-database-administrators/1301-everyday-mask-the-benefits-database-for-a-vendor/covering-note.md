Wanda, the masked copy, the script and MDR-1 are ready for Julia. Please have her read note 1 on MDR-1 before she signs.

**Decision for Julia**

The register's diagnosis rule doesn't hide the sensitive claims. I applied it exactly as written, but:
- It turns substance-use and HIV codes into R69. No real claim in the extract uses R69, so all 199 replaced claims (166 members) stand out as masked.
- All 199 are with three providers whose names the register releases: Copperline Behavioral Health, New Passage Recovery Center and Cholla Infectious Disease Clinic. A reader can therefore tell which kind of diagnosis was masked.

Fixing this needs a register change and a rerun. If she accepts it, the file is ready as it stands.

**Results**
- **Load:** the file loaded cleanly into an empty PostgreSQL 16.15 database using Sara's command.
- **MDR-1 checks:** all 13 show zero exceptions. I read all 428 call notes after redaction.
- **Row counts and totals:** these match the extract, except `change_log`, which the register empties (504 rows to 0).

**Before you file it**
- **Key location:** `/srv/dba/secure/dp07` didn't exist on the machine I used, so I created it there. If that isn't the utility host, move the folder across securely before January's run, and back it up. Without it, every member would get a new name, number and SSN.
- **Date prepared:** I entered December 14, the day the request opened. Change it if you file on another date.
- **Prepared by:** I left the name, signature and date blank.
- **Business associate agreement:** I haven't seen it. MDR-1 cites Sara's email saying it is countersigned and filed.

**For the monthly refresh**
- **Sign-in:** names, member numbers and SSNs will stay the same. Some substitute birth dates will change each month to keep ages right, and birth date is a sign-in field, so Sara's testers should look it up again after each load.
- **Call notes:** the script stops if a note contains a word it doesn't recognize, so an unfamiliar name can't slip through. Someone will need to clear those words, and the steps are at the top of the script.

Files are in output/:
- fundoffice_vendor_20261130.sql
- mask_fundoffice.py
- MDR-1_release_record.docx
