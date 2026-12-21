**From:** Lorraine Clark, IT Manager <lclark@panoramaambulance.com>
**To:** Igor Walsh
**Cc:** Malia Luna
**Date:** Wednesday, March 11, 2026, 8:12 AM
**Subject:** Restock 3.0, lot tracking (CR-2026-014), due Friday noon

Igor,

Malia's change request for lot and expiration tracking is approved. Please update restock.py to 3.0 and write the loader that goes with it. The CR is the specification. Follow it exactly, including file names, column order and sort order. Anything it doesn't mention stays the way 2.4 does it.

The attached supply.db is a copy of production from Tuesday morning, after the 3/9 run. Production ran 2.4 that night as usual, so this copy is yours to work on. Take it through Tuesday in this order:

1. Load Jacob and Aaron's lot count.
2. Receive receipts_2026-03-10.csv.
3. Run the restock for 2026-03-10 with that night's station counts.

I have also attached the 3/9 pick list so you can see what the night tech gets now.

Send me one folder with:

- restock.py, version 3.0
- load_lots.py
- supply.db as it stands after the three steps
- every CSV those steps produce: lot differences, pick list, shorts, pull list and reorder

Malia will check the pick list and the pull list against the shelves line by line, so the files have to come from the programs, with nothing fixed by hand afterward.

The supply room PC has Python 3.11 and openpyxl and nothing else. Don't use anything that needs another install. Keep it as a command-line program with the same commands. The night tech's batch file calls "receive" and "run" with the arguments they take today, and I don't want to touch it.

If a step fails partway, the database must be left as it was before that step started. Update the change history at the top of restock.py like the earlier versions.

I need this by noon Friday so Malia has the afternoon to check it before Monday's go-live.

Lorraine
