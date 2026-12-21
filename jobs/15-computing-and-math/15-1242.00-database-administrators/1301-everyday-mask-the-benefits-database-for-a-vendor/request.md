**Service request SR-2026-1187**
**Opened:** Monday, December 14, 2026, 8:12 AM
**Requested by:** Wanda Alexander, Operations Manager
**Assigned to:** Database Administrator
**Category:** Data security / external release
**Due:** Friday, December 18, 2026, 12:00 noon

**Masked copy of fundoffice for Ocotillo Bend Software**

Ocotillo Bend is building our member portal and needs a working copy of fundoffice to test against. Nothing that identifies a real member, family member, employer contact or staff member goes to them. Build the masked copy from the November 30, 2026 month-end extract.

Julia Weber approved revision 3.1 of the masking register last week. Apply it to every column, exactly as written. Sara Goldberg's email gives the file format and what their tests depend on. I have checked it against the register and the two agree.

Hand over three files:

1. **fundoffice_vendor_20261130.sql**. The masked database, complete and ready for Sara to load.
2. **The masking script**, SQL for psql or Python 3. The utility host has both. We will run it again every month on a new extract, so file names, the as-of date and the key location are to be supplied at run time. Put the run instructions at the top of the script.
3. **MDR-1**, completed, as .docx. Every line filled in, with figures taken from the finished file. Julia reviews and signs from this, so leave her signature and date blank.

Do not attach the key or crosswalk to this ticket. Nothing goes to Ocotillo Bend until Julia has signed.

**Attachments**
- fundoffice_20261130.sql (pg_dump, plain format)
- DP-07_masking_register_r3.1.xlsx
- MDR-1_release_record.docx
- Goldberg_2026-12-10_test_data_request.eml

W. Alexander
