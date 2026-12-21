**Corktown Conservation Genetics: Lab Tickets**

**Ticket:** LAB-412
**Opened:** Tue Oct 6, 2026
**From:** Minh Webb
**Type:** Data / database
**Needed by:** Fri Oct 16
**Subject:** Get the sturgeon data out of spreadsheets and into a real database

Hey,

Time to do the thing we keep saying we'll do. Three seasons of lake sturgeon samples and genotypes are spread over a sample log, two CSVs and a stack of GeneMapper exports, and every time a client asks about one fish somebody loses an afternoon.

Can you design a SQLite database for it and load everything we have, 2024 through now? It needs to follow a fish from capture to tube to DNA plate to run to allele call, and it has to cope with recaptures and reruns without anybody doing it by hand.

Karen and I wrote up how we count things and the four views people need. That's in `database_notes.docx`. Table design is your call.

What I'd like back:

- `sturgeon.sqlite`, loaded, with the views working
- `schema.sql`, which builds the same thing empty
- `data_dictionary.pdf`, with a diagram of the tables on one page, then each table and view with its columns, types, units and what they mean

Reggie is going to write the loader for new runs against your schema, and Karen will be querying it directly, so the dictionary is for the two of them.

In the folder:

- `sample_log_2024-2026.xlsx` (a tab per year, and yes, the columns drifted)
- `extraction_log.csv`
- `genotyping_runs.csv`
- `genemapper_export_2024.txt`, `_2025.txt`, `_2026.txt`
- `lab_reference.xlsx` (loci, sites, projects, staff)
- `database_notes.docx`

The last juvenile plate hasn't been run and the September fish haven't been extracted, so those will look unfinished. That's right, they are.

Thanks, I owe you a coney.

Minh
