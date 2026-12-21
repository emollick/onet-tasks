Selam,

The incident report and evidence workbook for ticket 26-0093 are finished. This was a Level 3 breach.

**The report goes to the insurance carrier by Friday 2/13, 07:40**, which is 72 hours from your discovery. Ronald also has four decisions to make, listed on page 1.

**What the logs show**
- **Access:** An outsider logged in to the VPN as mcarlson three times: 2/8 at 00:36:41, 2/8 at 02:47:09 and 2/10 at 01:13:35. The account had no token since 1/22. The logs show 12 wrong passwords on it before the first login, so the password was probably guessed.
- **Personal data:** The intruder opened 24 files. Four hold personal data, all Alder Creek's, 7,488 records in total:

| File | Records |
|---|---|
| Patron_Export_2025-12-31.csv | 6,842 |
| Expired_Cards_2025-12.csv | 418 |
| Collections_Referral_2026-01.xlsx (names with driver license numbers) | 214 |
| Staff_Contact_List.xlsx | 14 |

- **Copying:** The byte counts match whole files, so treat all four as copied. Mei's own file use is kept separate.
- **ILS:** It was not reached. The patron data came from an extract saved on the file server.
- **Catalog server:** The IPS logged 174 hits and no attack succeeded. It recorded 13 of them without blocking, and the web server refused those.

**Do these first**
1. **Load the block list.** The Addresses sheet has 25 addresses, one per row in column A. Block 198.18.250.30 outbound too, because the intruder's scanner was downloaded from it. None of the 25 is ours, our staff's or the vendor's, and Ronald's Phoenix address is not on it.
2. **Expect more guessing.** It was still going at 11:57:58 on 2/10. The intruder also tried mcarlson twice more after you disabled it.
3. **Check TLC-RDS01.** The intruder ran commands to create an account called helpdesk2 and to make mcarlson an administrator. The logs show no sign that either worked, but only a look at the server settles it. The scanner, ns.exe, is probably still there. Take a full copy of the server before cleaning it.
4. **Restrict hollis-circ.** It can also use the VPN without a token.

**Please check**
- The logs start on 2/5, so misuse between 1/22 and 2/4 can't be ruled out. Pull those logs if we still have them.
- I proposed the recommendation owners and due dates; change any that don't fit.
- The "still open" list reflects your ticket as of 2/10. Update it if anything has been done since.
- The report names Kyle as preparer, from the ticket assignment and ADM-14.

Files are in output/:
- Incident_Report_26-0093.docx
- Evidence_Workbook_26-0093.xlsx
