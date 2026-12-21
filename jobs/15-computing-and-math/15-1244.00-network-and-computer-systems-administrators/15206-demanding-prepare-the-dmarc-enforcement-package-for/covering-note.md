Delia, the package is ready: three zone files, the sender workbook and a four-page change plan. I haven't changed anything live. Two repairs need your approval today, and Bruce needs to change what he told the broker.

**Bruce: we should not be at reject on all three domains by the 30th.**
- **Policies:** sugaritetc.com and highmesafuel.com should go to quarantine, and sugariterewards.com to reject. The insurer's letter accepts either policy, so the $2.5M limit is safe.
- **Tank gauges:** 27 gauge sites can't pass until SD-WAN reaches them, January to March. Under reject, our leak-detection contractor's mail server could refuse an alarm.
- **Lost mail:** about 38,000 loyalty emails a day have failed since 1 October because of one bad DNS record. Under reject, all of them would have been refused.
- **Dates:** everything has to be done before the freeze at 18:00 on 13 November. The last switch is 10 November.

**Approve today (both are repairs):**
1. **Stop the bank-detail fraud that passes as us.** We gave up the Pueblo addresses in 2025 but left them in our SPF record. Someone there sent 2,328 messages in 30 days, 14 of them to our own staff. Amanda should check recent bank-detail changes.
2. **Fix the Brightlane key record.** This is the bad record behind the loyalty email failures.

**Before anyone acts**
- **Tuan must not load the finished zone files early, because they switch enforcement on.** The workbook's DNS loads tab gives the records and serials for each earlier date.
- Latoya needs to send Stipendia its form by tomorrow. Pay notices will then come from payroll@payroll.sugaritetc.com.
- Marketing's survey tool, Guestpulse, sends as us but isn't on the register. Ebony has until 30 October to change its From address, or surveys go to spam.

**Still to confirm**
- Pinon, the leak-detection contractor, has to confirm it receives forwarded alarms from those 27 sites.
- Sophia should ask the insurer whether our gateway exceptions for those sites are acceptable. Any extension request must reach them by 17:00 on 13 November.
- I assumed Harborgate can block by source address and signs after it adds the footer. The footer part gets tested on 27 October.
- I checked the finished records offline against every sending address in the data, not with BIND. Tuan should run `named-checkzone` before each load.

"Mail admin" in the plan means me. Section 5 of the plan lists the mail that will still have trouble.

Files are in /work/output:
- sugaritetc.com.zone
- highmesafuel.com.zone
- sugariterewards.com.zone
- sender_inventory.xlsx
- dmarc_change_plan.docx
