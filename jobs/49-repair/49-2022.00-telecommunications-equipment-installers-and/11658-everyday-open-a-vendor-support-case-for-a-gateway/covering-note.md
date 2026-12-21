Maria,

The TAC case is ready for 3:00. Both files are attached: the service request form and the log extract. The form is filled in except Talbridge's own "For TAC use" box.

**What it tells Talbridge**
- **Severity 2.** Slot 4 keeps dropping, and the workaround covers only 8 of its 22 phones. It isn't Severity 1 because the critical phones are all off slot 4 and working.
- **The problem is slot 4, not the card.** The log shows 17 drops since March 3 across three different cards. Each one starts with CRC errors on slot 4's backplane link, 60 to 93 seconds before the card goes down. No other slot shows those errors. That isn't in Larry's notes, so I put it up front.
- **Hardware is already requested.** Section 9 asks them to review the dumps and authorize a chassis, a supervisor card (SP-2), or both. It gives the Warehouse 2 ship-to address. It also says not to send us back through 7-4 and that we don't want another AM-24.
- **Firmware 41.24 is listed as not ruled out.** The other three gateways upgraded that night were clean when Larry checked on March 9, but that doesn't clear it here.

**Before you submit**
1. **Ask Larry if slot 4 has dropped since 9:20.** If it has, the form needs another row, and the extract, log, show tech and dump zip all need redoing.
2. **Check the dump zip.** I didn't have it. The form says it holds all 8 dumps, for drops 10 through 17.
3. **Check cage B for another AM-24.** The form says we have no unused one, because Larry's notes show the spare now in slot 5.

**After you submit**
- **Tonight's calls:** Talbridge has until 5:00 to make first contact, but you and Larry are off at 4:00. Hector works Sunday through Thursday nights, so I listed the on-call phone from 4:00 today until 10:00 Sunday night. Whoever has it should know this is coming.
- **Remote access:** It's off now. Steven needs an hour's notice and leaves at 5:00, so ask him by 4:00 if you want it open today. After that, it goes through on-call.
- **If they ship parts:** The swap takes the whole gateway down, including the fire panel dialers. It can only happen between midnight and 4:00 AM, with Michael Green's OK and notice to Sandra Vandenberg.

Files are in output/:
- TAC-SR-07_WO-26-03187.docx
- WO-26-03187_extract.txt
