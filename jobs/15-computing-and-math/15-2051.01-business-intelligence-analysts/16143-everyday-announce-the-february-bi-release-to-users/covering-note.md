Julie, all three files for release 2026.02 are finished and ready for Emma's sign-off. The bulletin runs four pages, with January's sections in January's order.

**January effect, from summed store figures**

| | Inside Sales | Inside Margin % | Average Basket |
|---|---|---|---|
| Company | -7.4% | +2.2 points | -3.3% |
| Smallest district move | -4.9% (District 8) | +1.5 points (Districts 5 and 8) | -2.1% (District 8) |
| Largest district move | -9.9% (District 1) | +3.0 points (District 1) | -4.8% (District 1) |

All eight districts are on page 1 of the bulletin, in the cover email and in the workbook. Average Basket is shown as a percent change because Barbara ruled out dollar figures.

**Action list:** 108 rows covering 79 people. I left off five disabled accounts, three service accounts and our five. I added sheets for the send list, old and new field names, the Inside Sales conditions and notes on how the list was built.

**Dictionary:** 10 fields are renamed, and six of those are also redefined. Nine are new and two are withdrawn. Three are reworded with no change to the calculation.

**Please settle these**
1. **Automated feeds on the retiring reports.** They will lose their source on April 1, and the change log has no plan for them. Tariq or Ethan should confirm what each one feeds.
   - `svc-signage` opens L-014 about twice a day.
   - `svc-sharepoint` subscribes to L-014 and L-037.
   - `svc-archive` pulls all four.
2. **Access for three Finance users.** e20869, e29699 and e37069 use L-014 and L-022 but have never opened R-101 or R-204. The catalog does not list Finance in the audience for either. Please check they have access before Tuesday.
3. **L-037 depends on the March release.** "Rank change vs prior week" is due on R-118 on March 22, nine days before L-037 stops. If that slips, L-037 should stay on.

**What I assumed**
- The Excel deadline is Monday, February 23, the first business day on the new release.
- Both emails go out on February 17.
- The release plan says all four old reports last run on Tuesday, March 31. Three of them run only on Mondays, so their last run is March 30. The bulletin says they "stop after March 31".
- Eight people connect Excel to the Workforce model. Those not listed for another reason are off the list, because no field in it is renamed. Their Inside Sales per Labor Hour will still move, and the bulletin says so.

I checked page layout in LibreOffice, not Word. Page 4 has room if Word breaks the pages differently.

Files are in output/:
- BI_Bulletin_2026.02.docx
- Emails_2026.02.docx
- Action_List_2026.02.xlsx
