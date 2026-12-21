Deepa, the architecture description (Word, 19 pages) and the workbook behind it are ready for the 25th. Page 1 is written for Patricia, Marcus and Carl, with room for their signatures.

**What it proposes:** three databases on the five servers you have.
- **Core:** sales, loyalty, gift cards and the close.
- **Ops:** price book, inventory and fuel.
- **Reporting:** on its own server.
- **Desert Star's card journal:** it stays in Tempe, because the Silver Mesa agreement bars card numbers there even when encrypted.

**Why not Tyler's single database:**

| | One database | This design | Limit |
|---|---|---|---|
| Las Vegas copy behind on price-push nights | 1.9 hours | Sales and gift cards: not behind | None for gift cards |
| Daily close if Las Vegas must confirm each commit | 5.3 hours at worst, late all 35 nights | 40 minutes | 2.5 hours |
| Log (WAL) held for reporting over a holiday weekend | 802 GB | 268 GB | 450 GB |

**Gift cards when the circuit is down:** registers and pumps keep taking them, because each store's controller keeps its own copy for 35 days. App reloads and bulk orders stop, because they have no second copy.
- **Patricia signs for:** rebuilding from store journals if Bakersfield is lost during an outage.
- **Marcus signs for:** about 10.4 hours a year without app reloads or bulk orders, and pauses of up to 20 seconds at the register.

**Before Patricia signs, please ask Corvane** whether the gift card approval number can hold 26 characters. The store journal doesn't say which card was used, so we have to put that in the number. If it can't, and Tuan can't route through Fresno either, cards would have to stop during outages.

**What can't be fully met** (section 7 has the full list):
- Reporting has only one live copy, so recovering it depends on Dmitri's backup plan.
- The 60 ms target is missed when traffic runs on the Barstow path.
- If Bakersfield is lost during a circuit outage, new member enrolments and EV sessions since the circuit dropped are gone.

**What was tested:** I ran the appendix SQL and the reporting failover on a small PostgreSQL 17.10 setup. Patroni (the failover manager), the circuit priorities and full volumes are untested. Appendix A10 lists the checks to run before the first store goes live.

**Raise with Dmitri now:** the replay copy in staging holds member data and encrypted card numbers.

My assumptions are in section 8, and the open points, each with an owner, are in section 9.

Files are in output/:
- Store_Hub_Architecture_Description_v1.0.docx
- Store_Hub_placement_and_sizing_v1.0.xlsx
