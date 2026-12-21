Brenda,

The November workbook and load file are ready. The load has 75 items: 9 new and 66 changed. The log runs from CHG_ID 4280 to 4606. After the fixes, every A and P row passes the section 6 checks.

**Freight class changes**

| Item | Old | New | Reason |
|---|---|---|---|
| 10040, 10110 | 100 | 92.5 | Qiaowang carton |
| 10190 | 125 | 100 | Qiaowang carton, now 4 layers |
| 30060 | 100 | 125 | Cubiscan |
| 38010 | 125 | 100 | Cubiscan |
| 22010, 38030 | 110 | 125 | Wrong in master |
| 26020 | 150 | 175 | Wrong in master |
| 34050 | 70 | 85 | Cases per pallet was 96, should be 84 |
| 52010 | 150 | 125 | Wrong in master |

The checks also corrected:
- **44070:** it was set at 9 layers, which is over the rack limit; it is now 8.
- **12010 and 48030:** case cube.
- **34120 and 50030:** country code.
- **30050, 30080 and 34140:** HTS format.

**Worth a look Wednesday**
1. **14060 and 14100 (9x9 clamshells):** Larry's scan of the new 14060 carton is noted "bulges". It measured 17.1 in. high against 16.5 on the notice. I loaded the scan per LDS-02, so 14060 stays at 3 layers. 14100 has the same carton size but wasn't scanned, so it goes to 4 layers at 71.5 in. If it bulges the same way, 4 layers would be 73.9 in., over the 72 in. rack limit. I'd have Lathrop measure it before building 4 high. The class is 125 either way.
2. **30060:** cases per layer drop from 10 to 9, and that is what moves the class. It rests on one scan, so a rescan would be worthwhile.

**Needs someone to act**
- **New case GTINs:** these four case counts changed, and the vendors need the new numbers for their cartons. The new cartons have been arriving since October 12, so old and new counts may both be in stock under the same item number. James and Larry should know before the 1st.

| Item | New count | New GTIN | Vendor |
|---|---|---|---|
| 10060 | 400 | 10614141003287 | Qiaowang |
| 10130 | 400 | 10614141003294 | Qiaowang |
| 14030 | 250 | 10614141003300 | Qiaowang |
| 28050 | 2500 | 10614141003317 | Tan Phat |

- **GTINs for the nine new items:** these are in the workbook and also need to go to their vendors.

**How I handled a few things**
- **Not due yet:** 10160, 12050, 12100 and 20160 went to PENDING, and 44050 stays there. Their item rows are unchanged.
- **20040:** I skipped the October 8 scan because it was the old carton.
- **Discontinued (D):** 10120, 10170, 12090, 24010, 30040, 50020 and 50070, based on Kayla's October 26 balances.
- **Log:** entries carry the initials JG, as before. I widened a few columns so the longer entries show.

Files are in output/:
- Item_Master_2026-11.xlsx
- LIM_LOAD_20261101.csv
