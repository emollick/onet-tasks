Frances,

The Q1 pack is ready: the metrics workbook, the Q2 paging rules and a two-page memo to the Committee.

**GW-A: my recommendation is no, do not retire it on April 30.** Take the three-month extension ($65,700) and decide in July. Larrabee needs our written answer by April 24, the day after the Committee meets.
- **Speed:** Ryan's figures stop the clock when the FCM receives a GW-B order, not when the exchange accepts it. Timed properly, GW-B's p99 is 214 ms, not 46. GW-A's is 210.
- **Open and close:** Treasury orders in those half hours went from a p99 of 140 ms on GW-A to 362 ms on GW-B.
- **RTY pilot:** it never put GW-B through an open or a close. ES, NQ and MFS have never used GW-B.

**Results**
- **Quarter:** all six metrics pass. M2 (197.8 ms against 200) and M3 (99.56% against 99.50%) are close.
- **March:** M1, M2 and M3 fail. The dashboard showed those three passing and M5 and M6 failing, and it was wrong on all five. All 24 monthly figures reconcile to zero.
- **Two outages are missing from the incident log.** On February 24, GW-B Treasuries were out for 29 minutes. On March 11, the hedge engine sent nothing for 47 minutes. Neither sent a page, and the logs do not show why either happened.

**Paging rules: please read before you sign**
- Against Q1 they send 14 pages, none false. The current rules sent 267, of which 263 were false. The new limits were set on Q1 data, so expect some false pages in Q2.
- Five of the six events page within 10 minutes. The March 26 slowdown takes 15, and nothing I tried was faster within the page limit. That needs the Committee's written agreement, so it is in the memo.
- The rules file says checks run every 60 seconds, but the Q1 pages came on five-minute marks. At five minutes, March 26 takes 19. This needs settling before go-live.
- The metrics job must be corrected, and the alert engine needs the parent order schedule, before the rules will work.

**Also open**
- Fifteen orders (105 contracts) have no recorded outcome. Please have the FCM confirm them now, because our position record could be wrong.
- March M4 is an estimate, because GW-B's clock ran about 3 ms slow from March 2. It passes either way.
- The owners and dates in the memo's action table are my proposals. I have not asked anyone, and Ryan has not seen these findings.

For Rosemary, the `Reperform` sheet rebuilds any order's times from its ID, and `Not_settled` lists what the logs cannot answer.

Eric

Files are in output/:
- Q1_2026_metrics_pack.xlsx
- alert_rules_Q2_2026.json
- Q1_2026_committee_memo.docx
