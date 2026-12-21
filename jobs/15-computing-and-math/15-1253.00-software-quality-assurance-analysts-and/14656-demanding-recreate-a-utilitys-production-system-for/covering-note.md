Hi Guadalupe,

The test setup for Tyler (zipped, with a README) and the three-page Word document for you and Raymond are attached.

**"July plus two thirds" is too mild for June.** The storm hit the places that had the fewest new meters last summer. With all of them in, about 18,400 smart meters lose power instead of 8,600, which is 2.15 times as many. On paper, the dispatch board falls almost 10 minutes behind at worst, against 3.4 last July. I built the main June storm that way, substation by substation, and your flat two-thirds version is in there too.

**Raymond's question.** We play July 14 first and compare it with your own graphs, against limits I've already set. If the copy can't reproduce July, you won't get a June number from us. Page 2 has the details.

**It hasn't run on Tyler's machines yet.** I rehearsed it on another machine, with small stand-ins for LineWatch, the queue, the web server and the web-traffic generator. The July backlog peaked at 23,562 readings, and yours was 23,633. That shows the package works, but not yet that LineWatch behaves the same way. The README lists what Tyler will be running for the first time.

**Please do now:** Keith's config file came with live passwords and the key to your text message account. I kept them out of the package, but please have them changed.

**For Raymond:**
- The "nightly" usage job on db01 runs at 6 pm Arizona time, in the middle of storm hours.
- If the line to Oracle drops, db01 stops saving anything until it's back.

**Questions, by March 27 if you can:**
1. Raymond: could you send the query plan for the dispatch board? Page 3 says exactly what to run.
2. Raymond: will db01 still wait for Oracle in June, and will Keith's carrier ticket shorten that line? I assumed nothing changes. This affects the answer more than anything else.
3. Guadalupe: is "every meter in" (June 30) the June you want? A storm in early June would be milder.

Hi back to Janice. Her slow board is in the copy too, on purpose.

Cheyenne

Files are in output/:
- aec-storm-lab.zip
- Aravaipa_storm_copy_explained.docx
