Yolanda,

The changed site, the memo and Kevin's run sheet are finished. In a test at the crowd we expect on June 25, all 297 bids went in, each in about 0.02 seconds. On May 28 the site failed 688 of 922 bids between 8:05 and 8:20 PM.

That test ran on my machine, not ours. Kevin repeats it on web1 on June 16 and gets a PASS or FAIL. If it fails, he puts the old site back, and June 17 is left to sort it out.

**For Harold**
- **What went wrong:** our own code was at fault. Every open lot page made the server write to disk every two seconds, and the site threw a bid out if anyone else wrote at the same moment.
- **On a phone:** the sale list shows its first picture in 1.1 seconds in my test, down from 5.5.
- **Ridgeline:** I am doing R1, R4 and R5 another way, and not doing R2 or R3. Four of the five, as written, would break our Terms of Sale. The $6,800 is not needed, and nothing new has to be bought.

**What I need from you**
1. **Should absentee bids entered in a lot's last three minutes extend the clock?** The Terms say they count like any other bid, but the office tool doesn't extend the clock or email the bidder who was passed. I left it alone. If you and Virginia want it changed for this sale, I need to know by Monday, June 15. Until then, the desk should enter them earlier than that.
2. **Can Accounts check lots with a voided or absentee bid before invoices go out on June 26?** The stored price meant for the settlement export isn't updated for those. The site itself shows the right price.

**What I could not test**
- The nginx settings file. Kevin checks it before it takes effect.
- iPhones, our real photos and the chime.
- The real mail relay. The run sheet has Kevin send a test email.

Please have someone open a lot on an iPhone that Tuesday evening.

Kevin must copy the new site over the old one, not replace it. The fonts and the chime exist only on web1. I dry-ran the file, database and put-back steps on a mock copy, but not the service restarts or nginx.

An earlier draft of the site zip was already in the output folder. I built on it, and this version replaces it.

Kai

Files are in output/:
- svac-web-sale215.zip
- Memo-web-site-before-June-25.docx
- Run-sheet-June-16.docx
