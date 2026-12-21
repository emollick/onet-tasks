Dylan,

SEQ-02, 03 and 04 are done, drawn from the code as it is now. The PDF is 11x17 landscape in the SEQ-01 style, version 1.0, dated 2026-12-11.

One page each was too cramped to read, so it's eight pages: SEQ-02 has two sheets, SEQ-03 three and SEQ-04 three. Step numbers run straight through each diagram. I added one thing SEQ-01 doesn't have, a "break" box meaning "stops here", and it's in the legend.

**For Brittany:** the BenchTrack calls are in bold on SEQ-03 sheet 3 and SEQ-04 sheets 1 and 3. If BenchTrack is down:
- **Creating or releasing a job:** the portal tries 6 times over about 16 minutes, then emails the desk. If BenchTrack rejects our data (a 4xx), it goes to the desk straight away.
- **The 10-minute check for changes:** it waits for the next run. Updates arrive late but aren't lost, and nobody is told.
- **BenchTrack fetches the model itself:** it downloads the file from S3 while creating the job, so the new system needs to do that too.

**Things the code doesn't settle, best asked of Janet before Thursday:**
1. What does the desk do when it "finishes by hand"? If the job number and the `in_production` status aren't put back on the portal order, the weigh-up never charges the balance.
2. What puts the payment hold on in BenchTrack? The portal only takes it off. The new system will have to put it on somehow.

**One for you, not urgent:** when charging a balance, any Stripe error other than a card error stops the whole run. The next run starts from the same place, so one order that keeps failing holds up every change after it. A balance of zero or less would probably do it. I drew it as it works now (SEQ-04 step 18).

**Before printing:** I left the name under the date blank, where SEQ-01 has yours. To fill it in, set `BY` at the top of `build.py` and run it again.

**Editing:** the source is one PlantUML text file per sheet. `build.py` turns them into the PDF and needs Python with reportlab. The files should also open in PlantUML itself, without the title block, but I didn't have it here to test.

Happy holidays!

Files are in output/:
- SEQ-02-to-04-trade-portal.pdf
- source/
