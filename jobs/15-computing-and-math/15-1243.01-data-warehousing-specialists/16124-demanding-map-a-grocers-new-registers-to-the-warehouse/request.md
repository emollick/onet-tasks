**To:** whoever picks up the Garza's mapping
**From:** Amber Robinson, Lakeshore Independent Grocers Exchange
**Date:** Tuesday, April 7, 2026

Hello, and thank you so much for taking this on. My leave starts tomorrow and this is the one job I hate to leave half done.

Garza's Market, one of our member grocers, has swapped its old TillPoint registers for a system called Basketline. We need a new mapping from Basketline into our warehouse, and on into the two marts, before their sales can appear in member reports again. Everything is in the folder: a two-week test export (register 3 at each store), Basketline's guide and code tables, our table definitions, our reference tables, the member rules, my TillPoint mapping and the email thread.

Three things, please:

1. **basketline_mapping.xlsx**, for Terrence King, who will build the loader from it starting Monday. Keep the layout of my TillPoint mapping: one tab per target table (the four `dw` tables that registers feed and the two marts), one row for every target column, the code crosswalks, and a tab showing where each source column goes or why we don't use it. Every product in Garza's item file that counts as merchandise needs one of our categories. Where a Basketline class doesn't go to a single category, list the products one by one.

2. **category_week_garza.csv**, the `mart.category_week` rows this export should contribute for fiscal weeks 5 and 6, worked out with your mapping. Same columns as the table, including the ALL rows. Terrence will check his loader against it, so it has to come from the rules as you wrote them.

3. **note_to_diana.docx**, two pages at most, for Diana Dean, who runs member reports. She isn't a database person. Tell her what she can say to Gary Garza about his request in the thread, what will be different or missing in his reports from now on, and anything you need her, Gary or Svetlana to decide or send.

Nobody will be able to answer questions before Monday, so where something is open, make the call, write down why, and carry on.

You'll be great at this. I owe you a kringle when I'm back!

Warmly,
Amber
