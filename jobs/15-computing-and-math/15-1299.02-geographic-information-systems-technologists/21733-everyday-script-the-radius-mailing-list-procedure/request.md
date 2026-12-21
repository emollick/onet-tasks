Marisol,

Tomorrow is my last day, so the radius script is yours. I never got past doing these by hand in QGIS, and Lorraine wants them run from a script from now on.

Please write it in Python. Rachel will run it from a command prompt with just the job number, like `python radius_list.py 26-141`. It reads the job's line in her order log, does what Lorraine's procedure says, and writes the job folder described in section 7. Her PC has Python 3.12 with pandas, openpyxl and shapely. There is no ArcGIS on it.

Files:

- `radius_procedure.docx`: Lorraine's rules. Follow them as written.
- `order_log_2026.xlsx`: Rachel's log, as of this afternoon (Thursday the 15th).
- `parcels_extract_2230.geojson`: county parcels around all four jobs below.
- `roll_extract_2026-27.csv`: assessor roll for the same area.
- `26-118_labels.xlsx`: an older job I redid by hand last week against this same roll. Your script should come out the same. Keep its sheets and column headings, because Betty's label merge depends on them.

We cut a new parcel and roll extract every few weeks, so make the file names easy to change. If Rachel types a job that isn't in the log, or the APN isn't in the extract, she should get a plain sentence telling her so.

Once it matches 26-118, run the three open jobs: 26-141, 26-142 and 26-143. The first two are due to clients Thursday the 22nd, and Kayla needs a day with the Check sheets, so please have everything in by Tuesday the 20th.

What to hand over:

- `radius_list.py`
- the finished job folders for 26-141, 26-142 and 26-143
- a one-page run sheet for Rachel (.docx): how to run it, how to point it at a new extract, and what the messages mean. She doesn't write code.

Thanks,
Dylan
