Alejandra,

The plan (Word, 6 pages), the field register (Excel) and the scripts (zip, 44 files in run order) are ready. Two things you told the board need correcting before January 27. Page 1 of the plan explains both in plain terms.

**1. It can't all be live by February 28.**
- The only open window in February is the 22nd. Testing doesn't finish until March 6, and our change rules don't allow untested code to go live.
- The stages are:

| Date | What is protected |
|---|---|
| March 8 | Bank details and incoming hiring files |
| March 22 | Document numbers, drug results and restriction notes |
| April 26 | SSN, birth date and court case numbers |
| June 22 | Older copies unreadable to our administrators |

- April 26 waits for GarnDesk, which retires on April 20. It can't handle encrypted fields, and its source code is lost.

**2. It can't be deterministic everywhere.**
- Clause 3.3 asks for the strongest form each field allows.
- 94% of drug results are negative. Under deterministic encryption, anyone could pick out the rest.
- I use deterministic encryption only where the database has to find an exact match. The Schedule B functions carry on, though ten of them work differently behind the screen.

**What I need by January 30**
- **From you:** the seven approvals in section 6. They include two written exceptions:
  - The month-end backups are locked for seven years and can't be deleted. We will take away the key that opens them.
  - A worker's hold status can hint at a drug result.
- **From Michelle:** a new alternate key custodian. The current one, Brian Hansen, manages the database administrators, so clause 4.1 rules him out.

**What you should know**
- **The scripts have not been run.** I had no SQL Server here, so I only checked them for structure. Their first run is the full-size rehearsal on the test system from February 12. The run sheet (file 00) lists what to prove first.
- **The March 8 window is three hours, not four,** because the clocks go forward. The plan fits, with 15 minutes to spare after a full backout.
- **Fifteen workers are on file twice under the same SSN.** Payroll must choose which record to keep by April 10.
- **Some settings must be filled in first.** Michelle's team enters the hardware module name and certificate IDs in file 01. Lars confirms the program names in file 09.
- **My assumptions are in section 7.** The main one is that a single Portal build can serve all three stages. Rosa needs to confirm that by January 30.

Files are in output/:
- 01_BBG_HR_Implementation_Plan.docx
- 02_BBG_HR_Field_Register.xlsx
- 03_BBG_HR_Scripts.zip
