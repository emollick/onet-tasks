Matthew,

The policy, the working papers and the one-page note to the Committee are finished and ready for the 23 July papers.

**Three things should not wait for the vote on 30 July:**
1. **Bill pay card page.** Paybrook's hosted page (`secure.paybrook.com/hpp/ovff-billpay`) loads our whole tag container, including session replay, beside an unframed card form. The replay tool, Glassline, masks only password boxes. Amanda should clear the container ID by 24 July. Your team should check whether any card numbers were recorded; the captures don't show that.
2. **Farm credit form.** By its trigger, the same replay tag also runs on `/credit/apply`, which collects Social Security numbers. I have scheduled the fix for 24 July. Please have those recordings checked too.
3. **Customer emails.** The confirmation page address carries the customer's email in readable form to Google, Meta, Microsoft and Pinterest, against our privacy notice. The earliest release that can fix it is 18 August. Betty should know now.

**What I decided**
- **Payment pages:** there are five today. v0.3 listed only one of them, plus `/billpay`, which takes no card data.
- **Scripts:** checkout goes from as many as 31 to six on 18 August. Marketing tags, chat and testing come off every payment page. Paybrook and Kestrel stay.
- **R26.16:** I ask for eight items, 29 of the 30 points.
- **Prebuy deposits:** these move on 11 August to a Paybrook page that is already built, with no release work.
- **Bidding:** no conversion action is lost. The two campaigns that bid on Add payment info ($55,007.60 in Q2) will bid on the delivery step instead.

**What I could not confirm**
- The wallet and prebuy pages were never captured, so I worked out their script lists from the container, templates and Paybrook settings. Captures are due by 4 August.
- I assumed Paybrook's deposit page can charge a fixed $250 and return a reference. Amanda confirms by 7 August. If it can't, the deposit button comes off and the two prebuy campaigns pause.
- I assumed PageWatch can log in and follow a customer's path. If it can't, a weekly browser capture replaces it.

**Dates with no slack**
- Daniel's written notice must reach TrailLink by 4 August; I scheduled it for 31 July.
- If R26.16 slips past 21 August, we lose one of the three weekly scans the QSA asked for.

Files are in output/:
- POL-DS-014_v1.0.docx
- POL-DS-014_working_papers.xlsx
- POL-DS-014_covering_note.docx
