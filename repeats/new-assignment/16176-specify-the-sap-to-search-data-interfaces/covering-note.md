Carolyn,

I've written the specification (Word, eight pages) and the field map (Excel). All four flows use production interfaces already in Stephen's register, run through Boomi, and need no new ABAP.

| Flow | Method | Live |
|---|---|---|
| Price and promo | INT-033 | Page Tue 12 Jan, Google Tue 19 Jan |
| Item data | INT-014 | Tue 19 Jan |
| Stock | INT-042, reset daily from INT-043 | Tue 9 Feb |
| Closed quotes | INT-052 | Tue 16 Feb |

Angela's last hand upload is Monday 18 January. The tightest daily limit is Google's product write quota, at 67 percent on a peak day.

**Decisions for the Board, besides the four methods**
1. **An exception to section 6.3 for the quote file.** It holds one day of orders, so its row count will often fall more than 10 percent and good files would be held.
2. **Late stock overnight.** SAP holds stock events from 23:30 to 02:30, so postings in that window miss Angela's targets. The worst case reaches the page at 02:57.

**Sample run**
- **Result:** Of Stephen's 167 items, 152 go to Google and 15 are left out, each with a reason. I recalculated the prices, stock, GTINs and weights a second way and they matched.
- **Price differences:** On 10 November, 8 sample pages did not match SAP. Six regular prices were too low, and two promos running since 1 November were missing. The sample tab shows the SAP prices. Tammy and Priya may want to fix these eight now; the Working tab lists them.

**To settle by 4 December**
- **Priya:** Can the Adobe catalog export run every night? The item flow depends on it.
- **Priya:** What feeds stock to Adobe today? The register shows nothing, and it must stop when ours starts.

The Boomi database must also be proven at 1.7 million stock balances by 18 December. The other open points are on page 8.

**Worth knowing**
- **Closed quotes:** At October's rate, 40 percent of invoiced web quotes will not reach Google Ads. Most have no Google click ID.
- **Owners:** I proposed Stephen as owner of all four interfaces. Please check that with him before Friday.
- **Phase-out items:** I read "nothing left" as nothing left after the reserve. That removes three sample items.

I added two tabs after the three you asked for: Working and Lookups, so Stephen can trace any mismatch.

Files are in /work/output:
- Search_SAP_Interface_Specification.docx
- Search_SAP_Field_Map.xlsx
