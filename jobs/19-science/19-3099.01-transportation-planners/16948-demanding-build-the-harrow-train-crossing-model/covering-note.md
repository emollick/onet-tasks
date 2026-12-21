Barbara,

The model, the filled-in results table and the note are ready. The note is four pages and answers each committee question by name.

| | 2026 today | 2040 no build | A: Airport bridge | B: Laramie bridge | C: Signal | D: Post |
|---|---|---|---|---|---|---|
| No way across town, minutes/day | 11 | 73 | 0 | 0 | 24 | 73 |
| Waiting at gates, vehicle-hours/weekday | 140 | 375 | 171 | 145 | 49 | 375 |
| Calls reached in 8 minutes | 93% | 89% | 87% | 96% | 93% | 96% |

- **Vernon's four trains:** He's right that four more trains alone change little. The harm comes from length. A long 2040 train waiting at CP Harrow covers all five crossings; no train in the September log was long enough to.
- **A:** It doesn't help the ambulance meet the 8-minute mark. The bridge is far from the hospital, and it closes Laramie and Cedar, the quickest routes to most south-side calls.
- **B:** No ambulance run is held up by a train. Highway traffic, including the Airport Road trucks, gets a longer trip.
- **C:** It clears every crossing in town. But a standing train would block County Road 29 two or three times a day, typically for 27 minutes. That is the only all-weather way in to 11 farmsteads and the feedlot.
- **D:** Nearly every daytime call is reached in 8 minutes. Nights, the trip to the ER and traffic don't change.

The model matches today's gate logs and ambulance times closely. Nobody has measured the lines at the gates, so the waiting figures are calculated.

**Two assumptions matter most; the rest are in the note:**
- **Gates under C:** I assumed the Stockyard gates go back up while a train stands 220 feet short of them. If they stay down, they are down about 236 minutes a day instead of 140. Please ask Vernon before the 27th.
- **Drivers:** I assumed they allow for the usual gate wait when they pick a street, which the plate survey supports. If they don't, B saves no waiting time.

**For Deepa:** She runs `python run_model.py` and edits only `scenarios.toml`. It took about 35 seconds here. I ran it on Python 3.13 and only checked that the code compiles on 3.11, so she should try it on her laptop this week. The folder includes the dispatch records, so please don't post it.

I dated the note October 22 and put Andrew's name on it; change either if you need to.

Files are in output/:
- Harrow_train_model_note.docx
- Harrow_results_table.xlsx
- harrow_model/ (start with README.txt)
