# Daily wind logs: how to run them

## Setting up (once)

Make a folder on the office PC, for example `C:\WindLogs`. Put these in it: `wind_log.py`, `station_register.xlsx`, `PSW_logo.png` and the station `.dat` files. If LoggerNet keeps the `.dat` files in another folder, leave them there and add `--data "that folder"` to every command below.

## Running it by hand

Open the folder, click the address bar, type `cmd` and press Enter. Then type one of these:

| To make | Type |
|---|---|
| Yesterday's logs | `python wind_log.py` |
| One day | `python wind_log.py 2026-10-05` |
| Several days | `python wind_log.py 2026-10-05 2026-10-11` |

If Windows does not know `python`, type `py` instead. Finished files go in the `logs` folder. Running the same dates again replaces the old files.

## Every morning, before you send

Open `last_run.txt` in the `logs` folder. Check that the date is yesterday's.

- **"Nothing needs attention"**: send the logs.
- **"CHECK THESE BEFORE SENDING"**: each line says which station and what to do. The other stations' logs are good to send.
- **"NO NEW LOG"**: that station's file was missing or unreadable. Fix the cause, then run again.
- **A file "could not be saved"**: close it in Acrobat or Excel, then run again.

## Scheduling it for 06:00

1. Open **Task Scheduler** and choose **Create Basic Task**. Name it `Wind logs`.
2. Trigger: **Daily**, at **6:00 AM**.
3. Action: **Start a program**. Program: `python`. Arguments: `wind_log.py` (and `--data "..."` if you need it). Start in: `C:\WindLogs`
4. Finish. Open the task's **Properties** and select **Run whether user is logged on or not**.
5. Right-click the task, choose **Run**, and check that `last_run.txt` has the present time. If not, type `where python` in the `cmd` window and use the path it shows as the Program.

The PC must be on and awake at 06:00.

## Adding or changing a station

Only the register changes. The program is not edited.

1. In `station_register.xlsx`, sheet **Stations**, add a row. Set Status to `Active`. Fill in all the columns up to In service. If there is no direction correction, type `0`.
2. The **Data file** name must match the LoggerNet file exactly, for example `PSW18_TenMin.dat`.
3. Save and close Excel, then run one day by hand and look at the page.

No log is made before the In service date. To stop a station, set Status to `Removed`.

Enter service visits on the **Service log** sheet before 06:00 the next day, in local clock time. If one is entered late, run that day again. Sensors can be `ALL`, `WIND`, `RAIN`, `TEMP` or `RH`.
