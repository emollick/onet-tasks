**MEMO**

**To:** Systems Engineering
**From:** Silvia Abernathy, Systems Manager, Islais Refreshment Services
**Date:** Thursday, January 15, 2026
**Re:** Prekit program for the city routes (SYS-0412)

Please write the prekit program. Dakota Valdez and Daniel Long have signed off on the rules, so this is ready to build.

Every night our vending machines report their counters. The program reads that file, works out what each machine on the next day's routes needs, decides which ones are worth a stop, and prints pick sheets so Daniel's night crew can fill a set of totes per machine. Drivers currently guess from the truck.

Attached:

- `prekit_requirements.docx`: the rules, output layouts and how it has to run. Daniel worked one machine by hand in section 9; your numbers should match his.
- `dex_field_guide.pdf`: Corvane's description of the poll file
- `poll_20260114.dex`: last night's poll
- `machines.csv`, `planogram.csv`, `last_service.csv`, `products.csv`: exports pulled to go with that poll

Send back one file, `prekit.zip`, containing:

- the Python source, with everything section 8 of the requirements asks for alongside it
- `prekit.ini`
- an `output` folder with the three files the program writes from last night's poll, for service today, January 15: `stops_20260115.csv`, `picks_20260115.csv` and `pick_sheets_20260115.xlsx`

Daniel will print the pick sheets and walk the aisles with them, so they need to work on paper. Dakota will go through the stops file machine by machine.

I need it by end of day Friday. First live run is Monday night, January 19, for Tuesday's routes.

Silvia
silvia.abernathy@islaisrefreshment.com
