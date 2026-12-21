# Write the web node install procedure: what the team of AIs handed in

[The task itself, and the first try](../../../jobs/15-computing-and-math/15-1299.01-web-administrators/14747-everyday-write-the-web-node-install-procedure/) · [the team of AIs](../../README.md) · [all the folders](../README.md)

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work, revised it and graded it, and no person has checked it.

This is the work as it stood after the first round of reviewers. The first try, the request and the files that came with it are on [the page of the task](../../../jobs/15-computing-and-math/15-1299.01-web-administrators/14747-everyday-write-the-web-node-install-procedure/). What the reviewers asked for, and what the AI said it did about each point, are in [the tables](../../../data/factory_points.csv).

## The files

Files ([all of them as text](handed-in-as-text.md)):

- [ITW-PRC-031\_Project\_Sites\_Web\_Node\_Build\_v1.0.docx](output/ITW-PRC-031_Project_Sites_Web_Node_Build_v1.0.docx) · Word document, 65 KB

## The covering note the AI wrote with it

Denise, ITW-PRC-031 v1.0 is ready for your review, marked for approval. It runs from bare VM to live in 55 steps over two evenings per box, because the certificate takes until the next business day. The full config files are in the back, filled in for each box.

The appendix files match Jose's capture of 07 except for each box's own values. The nginx files passed a syntax check in a scratch copy, on nginx 1.24 rather than 1.26. **Nobody has run the whole procedure on a RHEL box**, so stgweb02 on January 4 is its first real test.

**Before Nicholas signs**
- **Emergency stop:** please check section 6.2 with Tom. If a production node is hurting users when Network isn't staffed, it tells the builder to stop nginx so the load balancer drops the node in about 16 seconds. His email says to disable a node before stopping anything, so this is an exception to his rule.

**Before January 4**
1. **Vault access (REQ0419256)** is still open and waiting on Nicholas. Neither builder can finish the first evening without it, so ask him to clear it when he signs.
2. **Staging uploads access (REQ0419232)** is open with Storage, due December 16. stgweb02 can't be built until it's done.
3. **Can staging email real people?** It has had no scheduled jobs since November 20, so the first run on stgweb02 may send a backlog. Jesse is told to leave those jobs off until CHG0093655 says Web Platforms has cleared staging to send mail. The rest of the build goes ahead without it.
4. **Live code release:** new nodes must match what production is running that day, and the sheet doesn't show Jesse or Jessica having access to 07. Please put the release in CHG0093655 and CHG0093656 before each build starts, then again with that day's date on go-live day (January 5 and 7). **Without the dated note they won't go live.** For pubweb09, Jessica checks pubweb08.
5. **Upload test on stgweb02:** someone needs a staging WordPress login to upload a 100 MB file after go-live. If Jesse doesn't have one, it falls to us.

**Questions for you**
- Does any plugin or form on the project sites use PHP sessions? They're stored on each node separately, and the load balancer doesn't keep a visitor on one node. With 08 live next to 07, anything that uses them could fail now and then. We need to know before January 7.
- Can the builders do steps 1 to 6 a day or more early? Jose sent his certificate request at 1:36 pm and had it the next morning, but theirs will go in during the evening. If PKI counts that as the next day, each go-live slips. Those steps only need access they already have.

**Choices I made**
- WordPress's scheduled jobs go on stgweb02 only. 07 already runs them for production, and a second node would send every mailing twice.
- I left out Jose's load test, because on 08 and 09 it would hit the live database.
- Builders ask Network to enable a node by 10 pm, leaving an hour of cover before Network goes home at 11.

Section 7 is the part for six months from now: where things live, and which settings have to change together. Builders should work from the Word file, because copying from a PDF loses the indents in the config files.

The file is `output/ITW-PRC-031_Project_Sites_Web_Node_Build_v1.0.docx`.
