Denise, ITW-PRC-031 v1.0 is ready for your review, marked for approval. It runs from bare VM to live in 55 steps over two evenings per box, because the certificate takes until the next business day. The full config files are in the back, filled in for each box.

The appendix files match Jose's capture of 07 except for each box's own values. The nginx files passed a syntax check in a scratch copy, on nginx 1.24 rather than 1.26. **Nobody has run the whole procedure on a RHEL box**, so stgweb02 on January 4 is its first real test.

**Needs action before January 4**
1. **Vault access (REQ0419256)** is still open and waiting on Nicholas. Neither builder can finish the first evening without it, so ask him to clear it when he signs.
2. **Staging uploads access (REQ0419232)** is open with Storage, due December 16. stgweb02 can't be built until it's done.
3. **Live code release:** new nodes must match what production is running that day, but the sheet doesn't show Jesse or Jessica having access to 07. Please put the release in CHG0093655 and CHG0093656. If those say nothing, they'll use 2026.11.2. For pubweb09, Jessica checks pubweb08.
4. **Prepared by** and the revision author are blank for you to fill in.

**Questions for you**
- Can staging email real people? It has had no scheduled jobs since November 20, so the first run on stgweb02 may send a backlog.
- Will PKI count a request sent in the evening as that day's? Jose sent his at 1:36 pm. If not, each go-live slips a day.

**Choices I made**
- WordPress's scheduled jobs go on stgweb02 only. 07 already runs them for production, and a second node would send every mailing twice.
- I left out Jose's load test, because on 08 and 09 it would hit the live database.
- Builders ask Network to enable a node by 10 pm, leaving an hour of cover before Network goes home at 11.

Section 7 is the part for six months from now: where things live, and which settings have to change together. Builders should work from the Word file, because copying from a PDF loses the indents in the config files.

The file is `output/ITW-PRC-031_Project_Sites_Web_Node_Build_v1.0.docx`.
