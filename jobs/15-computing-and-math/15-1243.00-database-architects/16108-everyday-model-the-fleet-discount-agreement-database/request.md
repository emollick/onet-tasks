**From:** Noah Ramos <noah.ramos@lodgepoletravel.com>
**To:** Austin Alvarez <austin.alvarez@lodgepoletravel.com>
**Date:** Tuesday, November 10, 2026, 8:12 AM
**Subject:** Fleet discount tables

Morning Austin,

We're finally getting the fleet discount deals out of Beverly's spreadsheet. Jorge's crew starts building the agreement screen on Monday and needs tables to build against. Could you do the data model for it?

Everything you need is attached:

- `fleet_agreement_requirements.docx`: Samantha's write-up of how the deals work and what the screen, the nightly feed and billing need. Beverly and Julie have both been through it.
- `fleet_discounts.xlsx`: Beverly's workbook as of last night. The Legend tab explains her shorthand.
- `core_subset.sql`: this morning's dump of the core tables you'll hook into. Leave those as they are.
- `DA-STD-04_database_standards.pdf`: our standards, in case your copy is an old one.

What I'd like back:

1. `fleet_model.sql`: the new `fleet` schema, with tables, keys, constraints, indexes, comments and code rows, plus the views and functions for the three outputs in section 3 of Samantha's doc.
2. `fleet_load.sql`: everything in Beverly's workbook loaded into it, history included. She wants to look up a few of her own deals before Jorge's people touch anything.
3. `fleet_erd.pdf`: the one-page diagram. Jorge will pin it up by his desk.

It should run clean on Postgres 16 in an empty database: core dump first, then your model, then the load. If you have to make a call on something, make it and put a line in the script header so Jorge can see why.

End of day Thursday would be great. That gives me Friday to read it over coffee before it goes to Jorge.

Thanks,
Noah

Noah Ramos
Director, Data Architecture
Lodgepole Travel Centers, Sidney, Nebraska
