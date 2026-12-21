Grace, the May 14 zone file and the change request on Diane's template are both ready. Your three dates hold, but May 28 depends on Domara.

**Why we can't go straight to quarantine:** a quarter of our own mail would fail today, including every Domara statement. May 14 fixes everything except leasing and one outside mailing list, both covered below.

**Statements**
- Domara switches us over within 2 business days of hearing the records are live, so Tyrone needs to tell them Friday morning, May 15. That puts the switch at Tuesday, May 19.
- The first statements under quarantine go out June 1.
- The change request says no quarantine unless Domara shows five clean days first. If it doesn't, quarantine moves to June 4, and June 18 can still hold.

**Doormen's emails:** it is the same mess. PorterShift depends entirely on our approved-sender list, which is over the size limit, so receivers reject the check. May 14 fixes that and adds a signature. The first weekly schedule to check is May 21, so Frances should confirm then.

**What this won't stop**
- **Leasing:** Keylight can't sign as us until July 14. I gave leasing its own monitor-only policy so its mail keeps flowing, but that address can still be faked until a follow-up change.
- **Look-alike domains:** one faker already uses corlears-residents-notice.com. Reject can't block mail sent openly from that name, so Scott should know. I'd ask for a takedown.
- **Block associations mailing list:** staff posts to it (85 in 30 days) will go to junk, then be refused, unless the list owner changes a setting.

**Zach**
- The file only loads safely if the live serial is still 2026042301.
- I had no zone checker here, only my own syntax and sender tests, so run yours first.
- Look up the new Fixwell and Domara names before the window, since they weren't in your May 11 lookups.
- I also removed the four leftover Minutebook records and cut the DMARC record's TTL to 5 minutes so back-outs are quick.
- Once Domara switches, don't reload the old file, because it would break their mail.

**Please check before CAB**
- I put you down as go/no-go decider and Madison as preparer.
- The change request gives jobs to Tyrone, Frances, A. Simmons and Madison that they haven't agreed to yet.
- It also asks CAB to pre-approve back-outs outside the Thursday window.

Files are in output/:
- corlearsresidential.com.zone
- change_request_DMARC_2026-05-13.docx
