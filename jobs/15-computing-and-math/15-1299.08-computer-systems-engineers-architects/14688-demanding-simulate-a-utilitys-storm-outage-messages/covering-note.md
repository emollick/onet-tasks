Winona,

The report (three pages), the workbook and the model are ready.

**Today's settings miss objective A in all five cases.** They miss B in every case but Case 1. All of a substation's messages go to one worker, so a lost substation's messages pile up behind that worker while others sit idle.

**One set meets both objectives in Cases 1 to 4:**

| Setting | Now | Recommended | Needed for |
|---|---|---|---|
| Topic key | Substation | Feeder | All five cases |
| Forward rate | 90 a second | 120 a second | Level 4 storms |
| Workers per node | 6 | 12 | Case 3; also helps Case 5 |
| Acknowledgement timeout | 120 s | 480 s | Case 5 only |

**Case 5 (Level 4 from Appleton) can't meet A with any settings we're allowed.** On this set, its worst 15-minute window has 77% posted within 5 minutes, against the 95% needed. B is right on its limit, with the latest message at 14 to 16 minutes.

**Raul's and Sean's changes:**
- **On their own:** neither one meets A in any case, and nor do both together. Sean's 150 a second makes Level 4 worse: the latest message goes from 35 to 62 minutes.
- **As part of the set:** more workers and a higher rate are both needed.

**The model reproduces July 29, 2025 closely.** The longest wait in partition 6, where 0746's messages queued, was 13.4 minutes in the logs and 13.5 to 13.7 in the model. The Appleton figures are the least certain, because the only real run there posted 41 messages.

Questions for you:
1. **Is 12 workers a node acceptable, rather than 9?** Nine also passes Cases 1 to 4, but Case 3 fails if the database is 10% slower or there are 10% more messages. I recommend 12 because it holds in both.
2. **Do you want the timeout change?** Cases 1 to 4 pass without it, so it is the one to drop if you want fewer changes. In Case 5 it cuts the latest message from 27 to 16 minutes.
3. **Can Paul bring the August 30 window forward?** Until then, even a Level 3 storm would miss A.

I assumed Cases 4 and 5 start with the path already running in Appleton. BC-27 allows 20 minutes for the move, so moving during a storm would very likely miss B whatever the settings. The Appleton standby nodes are listed separately, so they need the same changes in the window.

Files are in output/:
- outage_message_path_report.docx
- outage_message_path_results.xlsx
- model/ (start with README.txt)
