Joan, it's a Sev 1, so please phone Timothy Singh now. The notice (PRA-SEC-2026-05, two pages), the evidence workbook and the review log are ready.

**For the call**
1. **Nine bidder accounts were signed in to by someone else on May 6 and 7.** They changed the email on three, the password on one, and opened the saved card page on three. That page shows the card brand, last four digits and billing address, not the full number. Bluestem needs to lock all nine.
2. **No reset links yet for B-11481, B-12341 or B-14329.** The intruder changed those emails, so a reset link would go to the intruder. Please tell Peggy too. B-11481 already asked for one on Friday.
3. **The web firewall (WAF) stopped blocking early Friday and was still off at the last reading, Sunday 23:55 Central (Monday 04:55 UTC).** The nightly package upgrade likely replaced its settings file. An SQL injection tool got 186 requests through on Saturday night.

The notice also covers the password attack itself and the log lines lost during Thursday's online close. WAF delay, agent heartbeat and blocklist age were within limits.

**What we don't know**
- whether anyone bid from the nine accounts
- whether the SQL injection got any data out
- what the 2,378 lost log lines were

**Dwight's question**
It's ours to fix, so it's in the review log and not in the notice. Our fail2ban login guard shut out the whole barn Wi-Fi twice on Saturday, 08:11 to 08:41 and 09:45 to 10:15 Central (13:11 to 13:41 and 14:45 to 15:15 UTC). Each time, two bidder numbers had five wrong passwords between them within ten minutes. The barn's address changed on Thursday, and our ignore list doesn't cover the new one. I haven't changed it, as you asked. It needs doing before the next barn sale.

**Before you send it**
- The notice goes out in your name, and "we" means Pond River.
- It asks Bluestem to agree with Dwight what the nine bidders are told, so let him know that's coming.
- The office and the barn also went over the "one source, many accounts" limit. I counted them but didn't report them, because both are ours. The workbook lists the barn's new address as not part of the attack, so Bluestem doesn't block it.
- Runbook section 4 still shows the barn's old address.

Files are in output/:
- PRA-SEC-2026-05_notice.docx
- PRA-SEC-2026-05_evidence.xlsx
- security_review_log_2026.xlsx
