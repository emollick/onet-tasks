Dylan,

The script is done and matches your 26-118. The Labels, Parcels and Check sheets are identical, and Counts differs only in the run date. All three open jobs are run, so Kayla can start on the Check sheets now.

| Job | Final distance | Parcels | Owner labels | Occupant labels | Applicant | Total labels | Check rows |
|---|---|---|---|---|---|---|---|
| 26-141 | 500 ft | 81 | 77 | 36 | 1 | 114 | 6 |
| 26-142 | 300 ft | 37 | 33 | 20 | 1 | 54 | 2 |
| 26-143 | 1,200 ft | 32 | 27 | 0 | 1 | 28 | 2 |

- **26-142:** it measures from three nursery lots: 243-600-003, plus 243-600-001 and 243-600-002. The nursery's lot across Alder Ridge Blvd (244-060-003) gets notice but isn't part of the contiguous property.
- **26-143:** it had 13 owners at 600 ft and 21 at 1,100 ft, then passed the 25 minimum at 1,200 ft with 27. I added rows at the bottom of its Counts sheet showing the count at each step.

**Worth a look before these go out**
- **26-141 distance:** the order says 500 ft, but every other City of Riverside job in the log is 300 ft. I ran it as ordered, per Lorraine's rule.
- **26-141, Navelencia Residential:** this owner has two mailing addresses on the roll, so it gets two labels (13 and 14). I read "list all of the owner's picked APNs" literally, so both labels list all four parcels. Lorraine can say if she wants them split.
- **26-143, label 4:** the roll has "C/O SNYDER FAMILYUST 1998", which looks garbled. It is printed as it stands on the roll.
- **Run date:** the Counts sheets say 12/11/2026 because that is my computer's clock. Rerunning on Rachel's PC will put her date on them.

**How the script behaves**
- **Lot lines:** two lots count as sharing a line if they run within 1.5 ft of each other for at least 6 ft. That allows for the county's linework and leaves out corner touches.
- **Blank owner names:** the procedure gives no Check reason for these, so I used NO OWNER NAME. None of these jobs has one.
- **Reruns:** running a job again renames the old folder instead of overwriting it, so Kayla's work is safe.
- **Edge of the extract:** it warns Rachel if a radius runs past the edge of the extract. None of these three does.

I tested it on Linux with Python 3.13, not on Rachel's Windows PC with 3.12. Have her run 26-118 first and compare it with yours. The run sheet is one page and covers running a job, changing extracts and the messages.

Everything is in `output/`:
- `radius_list.py`
- `radius_run_sheet.docx`
- `26-141/`
- `26-142/`
- `26-143/`
