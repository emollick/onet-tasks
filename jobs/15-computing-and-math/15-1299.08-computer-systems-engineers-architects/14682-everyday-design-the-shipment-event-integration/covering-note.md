Shirley,

The SVE architecture description (28 pages, sections A to K in the standard's order) and the workbook are finished and ready for the Board pack. The design fits on Lawrence's twelve hosts.

| What you asked for | Result | Limit |
|---|---|---|
| Interfaces, all 38 | 17 replaced, 18 kept, 3 dropped (already retired) | – |
| FreightDesk caught up after day-end | 03:33 at 2029 design volume | 04:00 |
| Nashville's 12-hour backlog cleared | 29 minutes at 0.11 Mbps | 30 minutes, 1 Mbps |
| Customer outputs back after losing a site | About 8 minutes | 15 minutes |
| Storage on each broker | 32 GB | 300 GB |

**Sizing:** The load is a few events a second, and the document says so. The hosts are there to survive failures, not to carry volume. Ten would do if services shared the voting hosts. Decision D18 says why I turned that down, because Gary may ask.

**The Board needs to decide one thing.** SV-06 says a customer is never sent the same event twice. If a webhook customer takes an event and its reply is lost, we can't tell. The design sends it again with the same ID. Read strictly, that breaks SV-06, so I put it on page 1 as the one exception.

**Four questions could come up on Thursday:**
1. **Lawrence:** Where do we test? The twelve hosts leave none for a test system.
2. **Isabella:** Is there room in FreightDesk? Posting every scan means about 143,000 postings a day on October volume, against about 38,000 interface status rows now.
3. **Isabella:** Are appointment times stored in Central, or in the consignee's local time? If local, Eastern customers would be told an hour late.
4. **Kai:** How often does a pickup reach us before its PRO exists? Those pickups would miss their time targets, and the counts don't show how many there are.

**Assumptions:** Step times and processing rates inside SVE are my estimates until a load test. The portal traffic figure of 500 open pages is a placeholder for Delia to replace. All of them are marked in the workbook, and section J lists every open question with an owner.

I checked the page layout in LibreOffice, not Word. Please page through it once in Word before it goes out.

Files are in /work/output:
- EA-AD-2026-14_SVE_Architecture.docx
- EA-AD-2026-14_SVE_Workbook.xlsx
