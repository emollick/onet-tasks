# Site notes

Running notes, newest first. AW = Abigail, DH = Dakota, web = web desk. All times Eastern.

## Log

**Thu Apr 16 (DH)** Rebooked the composer for the two missing recordings, he says end of April.

**Wed Apr 15 (web)** Samples. All the 2026 titles were uploaded as .ogg only, and older iPads and iPhones can't play those, the player just sits at 0:00. Made MP3s and put them live at 4 pm today for FV-2601 through FV-2614. FV-2615 (Toccatina on Lasst Uns Erfreuen) and FV-2616 (Evening Bells at Fineview) are still .ogg only. The files we have for those are rough mixes, waiting on the proper recordings. They do play on a computer in Chrome, Edge or Firefox.

**Tue Apr 14 (web)** Card processor stopped telling the shop about payments from 1:10 to 3:40 pm. Cards were charged but orders sat at "pending payment" and no emails went out. Re-sent the missed notices at 3:55 and all 5 stuck orders went to completed, emails out right after. No card data involved, just messages not getting through.

**Fri Apr 10 (web)** Testing the new theme: the copies box on the music pages has no label, so a screen reader has nothing to announce. Our miss. It's the only box on the page apart from Search at the top, and it comes straight before the Add to Cart button. Typing a number in it works normally. Label is written and tested, goes out with the next release, Fri Apr 24. Help page updated today too.

**Tue Apr 7 (web)** New theme and new host. Everybody got signed out once. Passwords carried over, nobody has to change theirs. Old *page* addresses forward to the new ones. The free PDFs moved as well:

| Old address | Now |
|---|---|
| /free/ringing-basics-chart.pdf | /library/files/ringing-basics-chart.pdf |
| /free/hand-assignments-3-octave.pdf | /library/files/hand-assignments-3-octave.pdf |
| /free/hand-assignments-5-octave.pdf | /library/files/hand-assignments-5-octave.pdf |
| /free/bell-care-checklist.pdf | retired, out of date. Replaced by the page /library/bell-care/ |

**Tue Mar 24 (web)** Download limit switched on: 5 per file, 30 days, for orders from today on. Anything older stays unlimited. Note for later: on an iPad the PDF opens in a tab, and every time that tab is reopened it fetches the file again and uses up one of the 5.

**Mon Mar 2 (AW)** "New for Spring 2026" newsletter sent, 1,140 addresses.

**Mon Feb 2 (web)** Moved all our mail to the new mail service. SPF and DKIM set up, DMARC on at p=none so we get reports first. Plan is to tighten to quarantine in May if the reports stay clean. One suppression list covers everything we send: if somebody hits "spam" on a newsletter, they stop getting receipts and password resets too.

## Where things are in admin

- **Reset downloads:** order page > Reset downloads. Puts every file on that order back to 5. Expiry date can be edited beside it.
- **Wrong email on an order:** order page > Billing email, save, then Resend order email.
- **Wrong name on the music:** order page > Licensee. The line is stamped on at the moment of download, so files already saved keep the old name.
- **Add copies:** customer does it from their own account. It joins the original order and gives that file a fresh 5 downloads and 30 days.
- **Refunds:** order page > Refund, full or part. DH or AW only. A refunded order loses its download links.
- **Tax exempt:** account page > Tax exempt (DH, once the certificate is in).
- **Password reset:** account page > Send reset link. Link is good for 24 hours.
- **Mail suppression:** mail service > Suppressions > find address > Reactivate. This turns the newsletter back on for them as well, so untick Newsletter on their account page.
- **Forwarding an old address:** Settings > Forwarding > Add. One line per address.
- **Close an account:** account page > Newsletter off, then Schedule deletion and pick the date.

## Shut-outs

More than 20 hits on downloads or accounts from one internet connection inside 5 minutes and the site answers "Too many requests" to that connection for an hour. Then it clears by itself. A whole school or church usually counts as one connection.

## The web@ inbox

- Orders by email are fine, send them to orders@ and DH does the order and emails a payment link.
- SEO and marketing pitches: no reply.
- "Security researchers": one short polite thanks, we don't pay for reports, we don't discuss settings. If it's something real, tell AW.
- The automatic reply is plain text only, so write web addresses out in full. It goes once to each sender in any 3 days.
