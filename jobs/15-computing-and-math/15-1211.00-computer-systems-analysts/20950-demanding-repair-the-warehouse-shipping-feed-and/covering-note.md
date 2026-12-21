Maxine,

The correction file, write-up, repaired program and restart steps are ready. The errors came from our side and started well before the weekend of May 16.

**What I found**
- **Start:** The first wrong weight reached your books on April 7, and the first missing shipment was April 16. A database change we made on April 11 caused the missing loads. A program change on May 6 made them much more frequent.
- **Billing since April 1:** 15 orders were billed more than once, 7 were billed short and 20 were not billed. Another 8 were billed once, at the wrong weight. I can't see your invoices, so "billed" means the shipping advice (945) posted.
- **Leticia's April 30 number:** Your books were 196 cases and 12,581.0 lb below our records, net. Some items were too high and others too low. The table by item is on page 2 of the write-up.
- **The correction file:** It has 180 rows and adds 1,187 cases and 85,090.98 lb, net. After it loads, every lot matches our records as of 2:00 pm Friday, except for two cases covered below.

**Before Ethan loads the file**
- Please make no hand entries for our location. The file was worked out from your ledger as of Friday afternoon, last posting 642775. If anything has posted since, don't load it, and call me.
- Please don't credit or bill anyone by hand until Ethan has confirmed what the load itself does to invoices.

**Calls I made**
- **Order 89039 was not a duplicate.** It went out on two trailers, 120 cases each. The file undoes your May 21 reversal. If the customer got a credit, that credit is wrong.
- **Order 88920:** Your cases were right. I replaced your estimated weight with the scale weight.
- **Your lab pull, QA-0512 (2 cases):** I left it alone. We have no record of it, so you will show 2 cases fewer than we do.
- **Dates:** Every row is dated May 22 because April is closed. The original dates are in the file.

**For Ethan**
- I replayed the old program from April 1 to May 22, and it reproduced your ledger line for line, apart from one message we had sent by hand. The repaired one put every line on once, at the right weight. Order 89138 was still waiting because your port had closed, so it is in the file.
- The repaired program has not yet run on our live database or gateway. Tuesday starts with a check that changes nothing. If it fails, we stay down, and nothing is lost.
- Tuesday's first message is control number 000004312, with 10 documents and 38 lines. The restart steps list what should be in it. The service starts only after Ethan says yes.

Curtis has a separate internal note in its own folder. Please leave that folder for him.

Madison

Files are in output/:
- 1_IJ1_correction_DUW_2026-05-22.csv
- 2_What_went_wrong_and_April_30.docx
- 3_program/ (start with READ_ME.txt)
- 4_Restart_steps_Tuesday.docx
- for_Curtis_only/
