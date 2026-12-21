The Batch 07 load file and log workbook are finished. All 993 index rows land in exactly one place, and the difference is zero at all six sites. I checked the load file against every rule in Sven's import spec and found no errors, but I could not run it in Corvane itself.

| | Index rows |
|---|---|
| Load file rows | 628 |
| Natives attached to those rows | 92 |
| Retention review | 193 |
| Held | 49 |
| Excluded (7 drafts, 24 duplicates) | 31 |
| **Total** | **993** |

**Jeanette**
- **SPW department code:** five objects are held because SPW is not on crosswalk v1.6. They need your ruling.
- **Legal holds:** every in-scope Oyster Creek and Almeda Road item carries its matter number. Three of them are not loading:
  - 0303942: damaged file
  - 0303005: .wpd file with no PDF
  - 0303460: duplicate
- **My call on two drawings:** 0305298 and 0302123 are .dwg files with no PDF. They fit both H3 and H8. Read strictly, the rules give H3, but I coded them H8 because that is the drawing-specific reason and it goes to Sandra Walsh. The log says so on both rows.
- **Staged files with no index row:** there are three. I can't tell which site they belong to, so the log asks Sanjay to check open holds before removing any.
- **Reconciliation tab:** the staging check and code counts are now broken out by site, because section 9 of the rules asks for it. Batch 06 showed totals only.

**Martha**
- **MISC items:** I typed 26 of the 29. You need to open the other three: 0304128, 0304469 and 0303639.
- **Dates:** I filled in 11 document dates and 4 effective dates. Each one is on the Values changed tab with its basis. Five letters have no usable date and are held for you.
- **Possible repeat:** CYPR-MISC-0001 calls itself a resubmitted copy of a groundwater report. It is not the same file as CYPR-GWM-0016, so both load.

**Sven**
- Import the CSV as posted. If you want to look at it in Excel, use a copy, because saving from Excel will strip the leading zeros on LegacyID.

**Held items by owner**

| Owner | Held |
|---|---|
| Sanjay McDonald | 19, plus the 3 files with no index row |
| Martha Price | 8 |
| Sandra Walsh | 7 |
| Jeanette Wood | 5 |
| Tyler Ford | 5 |
| Gregory Guerrero | 5 |

If any held item is cleared before Thursday, the load file has to be rebuilt and rechecked, not edited by hand.

Files are in output/:
- GPES_B07_LOAD.csv
- GPES_B07_LOG.xlsx
