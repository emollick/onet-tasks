Hi Thuy and Edward,

The nightly extraction is built, and I ran it for April 7, 8 and 9. The program, the landing files and manifests, and the three-page Word document are ready. A weeknight needs at most about 25½ of the 30 minutes Claimwright allows.

It has not touched the live system yet. I tested it on the copies, on a full-size made-up set of tables, and on a stand-in for the live connection.

**What we'll be behind on**
- **Outstanding checks:** some mornings the list will be a day behind, because the check run is still going at 1:00 am. On April 8, 28 payments ($95,234.23) still showed as requested; they are right in the April 9 files. This happened on 17 mornings since January 2025, usually after the first check run of the month. The program's log flags it.
- **Deleted file notes:** if a supervisor removes a note more than a week old, it stays with us until Sunday. Three such notes are in the April 9 landing but not in the copy. All other Claimwright rows match.
- **Billing:** run 2213 never reached us. It holds eight receipts and one adjustment from April 8. What members owe is still right.

**What I need from people**
- **Layla:** please recover run 2213 by May 7, before it expires.
- **Edward:** the first live load takes over two hours, so it has to be on a Sunday. For a May 1 start, that means April 26.
- **Edward:** will you ask Tamarack to start the check run at 8:00 pm? That would have fixed 13 of the 17 late mornings.
- **Janice and Regina:** which sole proprietors gave an EIN on their W-9? Claimwright doesn't say whether the number is an SSN, so I left all 38 blank. Individuals' numbers are blank too, so Janice will need those from Claimwright for the 1099s.
- **Regina:** if only the file notes run out of time, may the other six Claimwright tables still land? Your rules say no, so it is set that way. I'd say yes.

**One assumption:** April 7 was a Tuesday, and a full first load would not have fit that night. I treated it as a Sunday-style load, so April 8 and 9 had a complete starting point.

Regina can start building reports on the April files now, since the layout won't change. Live figures will follow the first Sunday load.

Everything is in `output/`:
- Nightly_extraction_plan.docx
- program/ (start with README.txt)
- landing_files/ (30 table files and 3 manifests)
