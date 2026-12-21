# Running the Camas matching program

`camas_match.py` reads the eight extract files and writes the Northgate load file and the reviewers' workbook. It takes a few seconds. It needs Python 3.8 or later and `openpyxl`. It changes nothing in either system.

## First run (already done, extracts of 01/09/2026)

    python camas_match.py --in inputs --out output --report

## The run on the final extracts of February 5

1. Put the eight new files in a new folder, for example `inputs_0205`. The names and layouts must be unchanged.
2. Get the reviewers' workbook back with **Decision** and **Link to** filled in on the first sheet. Decision is `LINK`, `NEW` or `HOLD`. A blank means not decided.
3. Ask Danielle how many reviewer minutes are left for February 6.
4. Run, with that number after `--minutes`:

       python camas_match.py --in inputs_0205 --out output_0205 --decisions review_worklist_completed.xlsx --previous output/camas_patient_load.csv --minutes 480 --report

   Pharmacist decisions always override the rules. Undecided profiles are ranked again with any new ones and held only up to the minutes given. The rest are loaded as NEW and go on the follow-up sheet. Profiles holding two patients are always held.
5. Check the screen output, in this order:

| Line | What to do |
|---|---|
| `LOAD FILE CHECK: PASSED` | The file was read back and met every rejection rule in section 5 of NCS-LOAD-4.2. If it says FAILED, do not send the file. |
| `WARNING` | Reviewer time is exceeded, or an extract has rows that belong to no patient. Settle it first. |
| `PRIVACY` and `READ THIS NOTE` | Read every one. A `READ THIS NOTE` that really is a confidential-contact request needs its wording added to `PRIVACY` in SETTINGS. Then run again. |
| `CHECK` | `PHONE LOST`: the newer Camas address has no phone. `NKA BESIDE ALLERGY`: must be corrected before loading. |
| `TEST WITH PLAN NUMBERS HIDDEN` | "Linked and the number contradicts" must be 0. If it is not, stop and look at those links. |

6. Read `changes_since_last_run.csv`. Every line should be explained by a decision, a new profile or a changed profile.
7. Send `camas_patient_load.csv` only. Do not sort it or open and save it in Excel: the row order matters (NEW, then LINK, then HOLD).

Keep both sets of extracts, the load files and the completed workbook for seven years (PHS-204 section 7). Northgate does not keep the Camas profile number on the prescriptions, so these files are the only way to trace a link later.

## How it decides

| Result | Rule codes | Evidence needed |
|---|---|---|
| LINK | L1, L2 | Same plan number **and** person code, with matching name and birth date (one may be a small slip or blank) |
| LINK | L3 | Same full first name, surname and birth date, plus address or phone |
| LINK | L4, L5 | Same full name and birth date, plus middle initial or ZIP. Not used for January 1 birth dates |
| LINK | L6 | Same name, address and phone, birth date one typing slip apart, no conflicting plan number |
| LINK to another Camas profile | M1 | Two Camas profiles for one patient who is not in RxCentral |
| NEW | D1, D2, N1 | Different person code in one family; different Medicaid or Medicare number; or no match |
| HOLD, or NEW with follow-up | U1-U7, S0, CONFLICT | U1 January 1 birth date; U2 birth date one slip apart; U3 no birth date; U4 initial only; U5 name and birth date only; the others are conflicting evidence |
| HOLD | MIXED | E-prescriptions on the profile name two patients |

Known quirks handled: ScriptLine person codes start at 00 and RxCentral at 01; Idaho Medicaid numbers are padded to ten digits in RxCentral; Jerome (C07) profiles added up to 03/04/2014 have day and month reversed; two-surname names, nicknames and surname changes; `APT`, `UNIT` and `#`.

Settings that may change (reviewer time, high-risk medicines, privacy wording, nicknames) are at the top of the program.
