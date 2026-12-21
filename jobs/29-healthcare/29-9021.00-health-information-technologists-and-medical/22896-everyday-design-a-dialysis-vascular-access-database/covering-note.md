Hi Cheyenne,

The three files are ready for Kathleen, who wants them by end of day Monday, July 20:

- **`vat_build.sql`** builds the whole database in one run. Its header lists what the DBAs do afterwards: passwords, facility list, first administrator.
- **`AccessTrack_database_design.docx`** is 13 pages and covers everything in section 10 of the standard.
- **`AccessTrack_data_dictionary.xlsx`** has the four sheets the standard asks for. I added a fifth, "Source values", which shows how the words in the old spreadsheets become codes.

**What I checked**
- **Build:** the script runs without an error on an empty PostgreSQL 16 database.
- **Sample data:** I loaded both feed excerpts, the facility list and the Blossom Hill log. Catheter days match Grace's own count for all 16 catheters, and the low-flow flags match her yellow cells for all 52 flows.
- **Rules and rights:** all 110 tests of the rules and of who can see or change what passed.
- **Speed:** with five years of made-up data, the slowest screen took 1.2 seconds against a 3-second target. That was one user at a time; a test with 320 users still has to be done before the pilot.

**Worth settling before the review** (full list in section 11 of the design document)
1. **Evelyn and Pamela:** only HIM can void an entry, as the requirements say. A nurse who enters something twice has to ask them.
2. **Evelyn:** while a new fistula is being tried, its treatments show up on the mismatch list (S8), because the catheter is still the access in use.
3. **Evelyn:** the old spreadsheets don't say how flows were measured. I assumed ultrasound dilution.
4. **Evelyn:** I added two fields to infection events: the culture result, so "no culture" and "negative" stay distinct, and a note.
5. **Astrid:** the census should start for all 212 clinics at the pilot. Otherwise the 60-day rule after a transfer can't work for clinics that join later.

**For Kathleen and Dwight**
- I chose service tier 2, and expect about 27 GB after five years.
- The document lists five places where the design departs from the standard.
- Some growth figures, such as new patients per year, are my assumptions and are marked as such.

The document doesn't name an author, so add yours if Kathleen expects one.
