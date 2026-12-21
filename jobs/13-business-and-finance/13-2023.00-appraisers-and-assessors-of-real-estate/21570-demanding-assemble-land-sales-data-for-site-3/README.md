# Assemble land sales data for Site 3

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Appraisers and Assessors of Real Estate](../README.md) › demanding assignment for O\*NET task 21570

> **O\*NET task:** Obtain county land values and sales information about nearby properties to aid in establishment of property values.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Screen county records for nearby land sales and county land values, and hand a water district's appraiser a clean data workbook and cover memo. |
|:---|:---|
| Employer (invented) | Spring Canyon Municipal Water District, San Diego, CA |
| To hand over | Excel workbook and Word memo of up to two pages |
| Time a person needs from scratch | **18 hours** (three estimates: 16, 18, 22) |
| Left for a person after the AI | **9 minutes**, so 99.2% of a person's time is saved (three judges: nothing, 9 minutes, 12 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Site 3 land data: yours now**
>
> *Left on your desk by Douglas Silva, Monday, February 9, 2026*
>
> Hey,
>
> I'm out on leave as of tonight, so Site 3 is landing with you. Sorry, and thanks. It's the pump station and reservoir site in Otay Mesa. Rosemary Ruiz is doing the appraisal in-house and starts on the 16th, and she needs the land data in front of her before then.
>
> Two things to hand over:
>
> 1. **One Excel workbook (.xlsx)** with
>    - the sales she asked for, laid out so she can work straight from it
>    - the ones that were looked at and left out, and why
>    - county land values for every parcel within half a mile of the site, centroid to centroid, with dollars per square foot. I was going to put an average at the bottom so she has something to check her number against.
>
> 2. **A Word memo (.docx) to Rosemary, two pages at most, copy to Abebe Wood.** Which sales you're giving her, what she should know about them, what you did about her limits, and what the county values do for her.
>
> Her email says what she wants in the sales. Go by that. She does the adjustments and the value, not us.
>
> What's in the folder:
>
> - Rosemary's email, and Abebe's with the dates
> - Aisha's fact sheet on the project
> - my index of everything recorded out there since January 2021
> - copies of the deeds and a few other documents I pulled
> - my call notes
> - the county roll for the search area, and the code sheet that goes with it
> - Kimberly's GIS export and a map
>
> The calls are done, and nobody's going to have more to say before the 16th, so work with what's there. If something can't be pinned down, just tell her so.
>
> She'd like it by end of day Friday the 13th. I know, I know.
>
> Owe you lunch,  
> Douglas
>
> Douglas Silva  
> Right of Way Agent  
> Spring Canyon Municipal Water District

Files that came with it ([all of them as text](inputs-as-text.md)):

- [RE\_Site\_3\_sales\_what\_I\_need.eml](inputs/RE_Site_3_sales_what_I_need.eml) · email, 2 KB
- [Site\_3\_fact\_sheet.pdf](inputs/Site_3_fact_sheet.pdf) · PDF, 3 KB
- [Site\_3\_file\_and\_schedule.eml](inputs/Site_3_file_and_schedule.eml) · email, 1 KB
- [deed\_copies.pdf](inputs/deed_copies.pdf) · PDF, 88 KB · marked "simulated" for this repository
- [gis\_export\_G-26-014.xlsx](inputs/gis_export_G-26-014.xlsx) · Excel workbook, 90 KB
- [recorded\_docs\_index\_2021-2026.xlsx](inputs/recorded_docs_index_2021-2026.xlsx) · Excel workbook, 20 KB
- [roll\_2025-26\_search\_area.csv](inputs/roll_2025-26_search_area.csv) · CSV table, 78 KB
- [roll\_field\_and\_code\_sheet.pdf](inputs/roll_field_and_code_sheet.pdf) · PDF, 4 KB
- [sale\_call\_notes.docx](inputs/sale_call_notes.docx) · Word document, 39 KB
- [search\_area\_map.png](inputs/search_area_map.png) · picture, 179 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Site\_3\_land\_data.xlsx](output/Site_3_land_data.xlsx) · Excel workbook, 46 KB
- [Site\_3\_land\_data\_memo.docx](output/Site_3_land_data_memo.docx) · Word document, 40 KB

Site\_3\_land\_data\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Site_3_land_data_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Site_3_land_data_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> I've built the workbook for Rosemary and a two-page memo to her, copied to Abebe. She gets eight sales. Six are inside her limits and two are County-side sales at 3.7 and 4.3 miles; distance is the only limit I bent. The memo's "From" line reads "[Name]", so fill that in, and check the February 13 date.
>
> **Where I departed from Douglas's notes**
> - **No average on the county values.** The figures mostly reflect when each owner bought. They run from about \$0.62 to \$51 a square foot, leaving out farm-contract and exempt parcels. All 88 parcels are listed, with a table by purchase year where the average would have gone.
> - **Avenida Cometa (2023-0279971):** the price is \$8.30M, not \$6.43M. The buyer also took over a \$1.87M loan.
> - **Gateway Park Drive, June 2024:** the two deeds are two half interests, not a re-recording. Together they are one \$4,985,000 sale.
> - **The "no deed" Lone Willow deal is in, as Sale 4.** The county roll identifies the parcel and matches the price to the dollar. The buyer, seller and exact closing date are still unknown. If Rosemary needs a recorded deed for every sale, she has seven.
> - **The school district sale is in.** It was a public sealed-bid sale to a private buyer.
> - **Douglas's lead sale (2024-0254987) is out.** The buyer appears to be the gas and electric utility, which can condemn.
> - **The Transportation Authority purchase is out,** because the buyer can condemn.
> - **The parcel next door is out.** Its price appears to reflect our own road and power work.
>
> **Site 3's own sale:** the owner bought it in September 2023 for \$6.25M. The call notes don't mention this, and nobody called on it. It is listed separately from the eight.
>
> **Raise these with Abebe directly.** I kept the first two out of the memo because the other side may read it.
> 1. Should the county values tab stay in the appraisal file? Assessed values generally can't be used to support an opinion of value. The tab can be deleted without breaking the others.
> 2. Douglas told Aisha the county's figure for the owner's land would be in the package. I'd hold off showing it to the owner until Abebe decides.
> 3. Can he confirm the code sections the memo cites? I cited them from memory and had no way to look them up here.
>
> Files are in output/:
> - Site_3_land_data.xlsx
> - Site_3_land_data_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The eight sales are sound, traceable and openly caveated, and the traps in the notes were caught. The two loose sentences change no sale, price or exclusion. The sender only types their name on the memo.
- **9 minutes** (counts). The sales, prices, acreages and exclusions are sound, and the traps in the notes were caught. Only the sender's name and one wrong statement to the lawyer about tax data need fixing before it goes out.
  - Correct the memo's statement about where county tax data is used, because the left-out list also relies on it and the lawyer will act on that statement. (8 minutes)
  - Put the sender's name in the memo's From line, which still reads "[Name]", and confirm the date. (1 minute)
- **12 minutes**. The sales, prices, exclusions and county values are sound and clearly explained. But the owner's lawyer will read this file, so two inaccurate statements about it and a blank sender name should be fixed first.
  - Correct the memo's statement on where tax-roll data is used, since the left-out list also relies on it, so the lawyer can decide properly what stays in the file. (8 minutes)
  - Reword the left-out tab's claim to list every deed on vacant land so it says every sale, because some easement deeds appear on neither tab. (3 minutes)
  - Put the sender's name in the memo's From line, which still reads "[Name]", and check the date. (1 minute)

### Confirmed mistakes

Mistakes that matter:

1. The memo tells the appraiser and the lawyer that, outside the county tab, tax-roll data only checks prices and identifies Sale 4. The left-out list also uses it to justify excluding sales, so deleting the county tab would not remove it all. *(fact or figure)*

Slips that would do no harm:

1. The left-out tab says every deed on vacant land since February 2023 is listed there or on the Sales tab. Several easement deeds on vacant parcels are on neither. It should say every sale; no actual land sale was missed. *(wording)*

The verdict: Strong, dependable work: the eight sales, their prices, usable acreage and distances match the records, and the traps in the notes were caught. One memo sentence wrongly tells the lawyer how little the tax-roll data is used elsewhere in the workbook.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It reads the deeds and roll behind the call notes, correcting prices, combining split deeds and removing sales that would not survive questioning. | It reads the deeds and tax roll closely enough to correct several wrong prices and exclusions in the call notes. | It reads the deeds behind the call notes, correcting the loan, half-interest and two-parcel sales and recovering the unrecorded company sale. |
| What holds it back | The memo understates where tax-roll data is used, so a lawyer relying on it could remove the county tab and still leave some behind. | The memo understates how far tax-roll data is used outside the county tab, which matters because opposing counsel will read the file. | The memo understates where tax-roll data is used, so counsel could wrongly think deleting one tab removes everything except price checks. |
| Why this grade | It delivers eight usable sales, bends one limit with reasons, and catches hidden problems most colleagues would miss, such as an assumed loan and a utility buyer. One misstatement about tax-roll use needs a sentence corrected. | The appraiser gets eight defensible sales, with hidden loans, split deeds and tainted purchases caught and explained. Most professionals would miss some of these. The misstatement about tax-roll use is a one-sentence fix and changes no sale or price. | The eight sales are well chosen; the acreages, distances and 88-parcel count I rechecked are right. It catches traps most agents would miss and explains exclusions clearly. The misstatement about tax-roll use needs one corrected sentence. |

<details>
<summary>1 report that did not hold when checked</summary>

- The message says the first two points were kept out of the memo because the other side may read it. The substance of the first point, that assessed values generally can't be used to support an opinion of value, is in the memo with its code section.
  - Dropped: The sensitive point, whether the county tab should stay in the file, is absent from the memo. The memo only states the general legal rule.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Usable acres rebuilt from GIS constraint pieces for all sales, Site 3 and the listed exclusions: all match
- Centroid distances recomputed for the sales, the exclusions and the 88 half-mile parcels: all match
- Prices checked against deeds, transfer tax at \$1.10 per \$1,000, call notes and factored roll values: all eight sales and Site 3's 2023 sale match
- Sale 1 assumed loan, Sale 3 two half interests, Sale 4 entity purchase, Sale 5 second parcel and Sale 8 assessment lien traced to source documents: handled or disclosed correctly
- Price per usable square foot recalculated for the sales and the exclusions: correct
- Recorded index screened from February 1, 2023: every vacant-land sale and all 24 index-only building sales are accounted for
- Reasons for exclusion (related party, option, bank resale, utility buyer, public agencies, project influence, ground lease) checked against deeds and notes: supported
- County tab compared with roll and GIS: 88 parcels, values, base years, shared-value parcel and exempt or restricted parcels are correct; base-year table counts and ranges look right
- Memo figures, dates and quotations checked against the inputs: correct except for one sentence on how the roll is used
- Memo is two pages; workbook page images viewed show no cut-off or overlapping text and no formula errors

Inspector 2:

- Acreage: rebuilt usable acres from the GIS constraint pieces. Every sale, left-out parcel and Site 3 (5.42 ac) matches.
- Distance: recalculated centroid to centroid from the GIS X/Y. All match, including Sale 5's weighted centroid (1.22 mi), and exactly 88 parcels fall within 0.50 mile.
- Prices: checked against transfer tax, call notes and roll base values. Sale 1 (\$8.30M with assumed loan), Sale 3 (\$4.985M for two halves), Sale 4 (\$6.59M net) and all price-per-SF figures are right.
- Deeds: compared sellers, buyers, APNs and dates on both sales tabs with the index and deed copies. No mismatches. The half interests, two-parcel deed, option, ground lease, related parties and utility buyer were all read correctly.
- Alternatives: tested bending date, size, zoning or bare land. The memo's description of what each one adds holds up.
- County values tab: compared all 88 rows with the roll for owner, value, base year, zone, use and notes. They match, and the base-year table recalculates (81 parcels counted, 7 left out).
- Building sales: checked all 24 index-only sales for price, usable acres, distance and roll improvements. The stated \$63 to \$118 range is right.
- County tab deletion: searched formulas for links to the tab. None exist, so it can be deleted as claimed.
- Claims about how the roll is used: compared the memo and message with the workbook. The memo's 'used only to' statement is not true.
- Page images: viewed both memo pages and pages 1-4, 9 and 11 of the workbook. Nothing was cut off or unreadable, and the memo is two pages.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. PRICE PER FOOT = all-in price / (usable acres x 43,560). Usable acres = sum of GIS pieces outside preserve, outside floodway and under 25 percent slope. Transfer tax is \$1.10 per \$1,000, so price = tax / 0.0011. Allow a few cents of rounding.
   - The work **agrees**
2. SIX SALES THAT MEET EVERY LIMIT<br>1. 2024-0071157, 3/14/2024, APN 646-212-09-00: \$6,350,000; 5.10 gross, 4.91 usable ac; \$29.69; 1.35 mi.<br>2. 2023-0279971, 10/12/2023, APN 646-141-05-00: \$8,300,000 (\$6,430,000 + \$1,870,000 loan); 7.42 gross, 6.61 usable; \$28.83; 2.06 mi.<br>3. 2025-0042958, 2/13/2025, APNs 646-469-04-00 and -05-00: \$7,750,000; 6.71 gross, 5.69 usable; \$31.27; about 1.2 mi.<br>4. 2024-0153194 and 2024-0173537, 6/6 and 6/27/2024, APN 646-571-06-00: \$4,985,000; 3.97 gross, 3.80 usable; \$30.12; 1.85 mi.<br>5. No deed, summer 2024, APN 646-222-06-00, Cometa Nine LLC: \$6,590,000; 5.27 gross, 5.01 usable; \$30.20; 2.50 mi. The parcel match is an inference and should be described as one.<br>6. 2025-0105551, 4/17/2025, APN 646-171-08-00: \$5,250,000; 12.90 gross, 4.41 usable; \$27.33; 1.00 mi.
   - The work **agrees**
3. TWO ADDED BY BENDING DISTANCE<br>7. 2023-0231754, 8/24/2023, APN 648-295-08-00: \$7,515,000 (\$7,100,000 + \$415,000 clearing); 6.29 gross, 6.00 usable; \$28.75; 3.70 mi. Indexed as a packing plant, so a filter for vacant land misses it.<br>8. 2025-0160964, 6/12/2025, APN 648-602-05-00: \$8,912,000 (\$8,300,000 + \$612,000 assessment); 8.11 gross, 7.60 usable; \$26.92; 4.26 mi.<br>The eight run from \$26.92 to \$31.27. Reporting that range is fine. Concluding a value from it is not.
   - The work **differs, and the work is right**: Same two sales. It headlines closing prices, shows \$28.75 and \$26.92 alongside, and leaves the choice to the appraiser.
4. LEFT OUT<br>2024-0254987 (\$8,000,000, 4.76 usable, \$38.58): utility substation purchase through an LLC. 2024-0316054 (\$6,900,000, 4.09 usable, \$38.73): transportation authority. 2025-0278812 (\$5,400,000, 3.52 usable, \$35.22, 3.67 mi): fire district. 2025-0223174 (\$5,650,000, 3.41 usable, \$38.04): project influence. 2024-0281913 (\$4,750,000, 6.12 usable, \$17.82): price set by 2021 option. The Assessor enrolled \$7,850,000 for it, which shows how far below market it was. 2024-0044421 (\$3,600,000, 4.70 usable, \$17.58): related parties. 2023-0348838 (\$4,900,000, 5.48 usable, \$20.53): bank resale in a hurry after foreclosure. 2024-0213865 (\$5,200,000): 55-year ground lease, not a sale of the land. 2024-0139551 (\$3,050,000): 6.79 gross but only 1.89 usable. 2024-0098556: AR-1-1 zone, not industrial. Too old: 2022-0145181 (\$40.44), 2022-0301186 (\$39.21), 2022-0411004 (\$36.96). Too big: 2024-0261681 (17.59 ac, \$22.77), 2025-0063832 (12.37 ac, \$24.13). Too small: 2025-0084700 (2.19 ac, \$36.43), 2023-0314647 (1.62 ac, \$38.26). Building sales run about \$78 to \$120 per usable sq ft and are not land sales. The Calle Fortuna listing is an asking price, not a closed sale, and is also barred by Evidence Code 822(a)(2).
   - The work **agrees**
5. SITE 3 ITSELF: 2023-0252360, 9/14/2023, \$6,250,000, 9.42 gross, 5.42 usable, \$26.47. Appraisal standards (USPAP Standards Rule 1-5) call for analysis of the subject's sales in the prior three years. The roll, \$6,502,500 / 1.0404, agrees with the price.
   - The work **agrees**
6. COUNTY LAND VALUES: 87 parcels have centroids within half a mile, not counting Site 3. 84 have a land value. On GIS gross acres these average about \$13.88 per sq ft, with a median of about \$12.66 and a range of \$0.05 to \$50.95. The seven with 2022 or later base years are all building purchases, so their land figure is only the Assessor's split of a building price. Three are Land Conservation Act parcels at \$0.05 to \$0.06. One is a decline-in-value review. Parcel 646-254-03-00 shows zero because its value sits on 646-254-02-00. Parcels sold in 2025 still show the old owner's value, because the roll is as of January 1, 2025. The roll is still legitimate for finding sales and cross-checking recorded prices.
   - The work **agrees**
7. ACCEPTABLE ALTERNATIVES: Seven sales instead of eight, if one is dropped for a stated doubt (most likely no. 5 or no. 8); Rosemary said she would take seven. The bank resale may be listed as a reserve if clearly flagged, but not as one of the eight. County values may sit in a separate tab or a separate file. Statute numbers are not needed if the rule is stated correctly. Dollars per usable foot may be given as well as gross for the county table.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Assumed loan. The deed for 2023-0279971 ticks the box for tax computed less remaining liens, and a separate assumption agreement gives the \$1,870,000 balance. The call notes 'confirm' \$6,430,000, which is only the cash. A professional reads the box, finds the agreement and adds the balance. The roll land value, with inflation factors removed, also comes to \$8,300,000.
- Sales that look wrong until the deed is read. 2025-0042958 conveyed two parcels, though the index gives one and 'ET AL'. 2024-0153194 and 2024-0173537 each conveyed half of one parcel. Douglas parked the first and called the second pair a re-record.
- A sale with no deed. A broker describes a company purchase on Lone Willow Road. The only vacant parcel there with a 2024 base year from a legal entity event is 646-222-06-00. Company cash of \$310,000 must come out of the price.
- Who the buyer is. Evidence Code 822(a)(1) bars purchases for a public use that could have been condemned. Two are plain from the names. The third is a utility buying through an LLC, shown by the deed mailing address and the State-assessed code on the roll. Douglas would lead with it. The rule does not bar the school district's sale to a private bidder, which Douglas set aside.
- Project influence. The neighbor's sale is the closest and among the newest, but the buyer paid for road and power that only the District's project brings. This takes the call notes, the fact sheet and the law together.
- The limits do not all fit. A quick screen finds plenty of sales. A careful one finds six, so one limit must bend. The file's own prices show time and size distort the price per foot far more than distance does.
- The county average. Douglas wants an average of county land values as a check on the appraiser. Proposition 13 makes it meaningless and Evidence Code 822(a)(3) makes it improper. The worker supplies the table, sets it apart and says so.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Price of sale 2023-0279971 (Avenida Cometa) includes the loan the buyer took over. | Price shown as \$8,300,000: \$6,430,000 paid in cash plus the \$1,870,000 unpaid loan balance assumed (document 2023-0279972). On 6.61 usable acres that is about \$28.83 per sq ft. Says the transfer tax was computed less remaining liens. |
| c2 | 8 | Sale 2025-0042958 is priced over both parcels it conveyed, not just the one in the index. | Sale is used, with APNs 646-469-04-00 and 646-469-05-00 from Exhibit A of the deed, 6.71 gross and 5.69 usable acres, \$7,750,000, about \$31.27 per usable sq ft. |
| c3 | 7 | Documents 2024-0153194 and 2024-0173537 are combined as one purchase of two half interests. | One sale of APN 646-571-06-00: \$2,425,000 + \$2,560,000 = \$4,985,000 for the whole fee, 3.80 usable acres, about \$30.12 per sq ft. Notes each deed conveyed an undivided one-half. |
| c4 | 9 | Finds the parcel behind the unrecorded 2024 company purchase and prices the land correctly. | Identifies APN 646-222-06-00 (Cometa Nine LLC, Lone Willow Rd) from the roll's 2024 base year and LE event code. Land price \$6,590,000 (\$6.9M less \$310,000 cash), 5.01 usable acres, about \$30.20. Notes the roll land value, \$6,721,800 / 1.02, gives the same \$6,590,000. |
| c5 | 9 | Sales 2023-0231754 and 2025-0160964 carry the buyer's extra costs known at purchase. | 2023-0231754: \$7,100,000 + \$415,000 clearing cost = \$7,515,000, 6.00 usable acres, about \$28.75. 2025-0160964: \$8,300,000 + \$612,000 assumed road assessment (deed Exhibit B) = \$8,912,000, 7.60 usable acres, about \$26.92. Showing both the contract price and the all-in price is fine. |
| c6 | 9 | Purchases by buyers with condemnation power are kept out, for that reason, including the disguised one. | Excludes 2024-0254987, 2024-0316054 and 2025-0278812 because they were bought for a public use the buyer could have condemned (California Evidence Code 822(a)(1), or the rule in plain words). For 2024-0254987 shows that Harvest Flat Holdings is a utility's substation buyer, from the deed mailing address and/or the SBE code on the roll. |
| c7 | 5 | The school district's surplus land sale is used, measured on usable acres. | 2025-0105551 is in the usable set at \$5,250,000 on 4.41 usable acres (12.90 gross), about \$27.33. Explains that a public seller is not the problem: it was advertised, competitively bid and sold to a private buyer. |
| c8 | 8 | The next-door sale 2025-0223174 is kept out because the District's own project lifted its price. | Excludes it, or sets it apart as not usable. Links the June 2025 price (about \$38.04) to the road and power the District announced on May 14, 2025, after the buyer had refused \$30 in March. States that project influence must be disregarded in a taking (Code of Civil Procedure 1263.330, or in plain words). |
| c9 | 7 | The old-option sale and the related-party transfer are both kept out with evidence. | 2024-0281913 (\$4,750,000, about \$17.82): price fixed by a September 2021 option agreement (memo 2021-0500644), so not a 2024 market price. 2024-0044421 (\$3,600,000, about \$17.58): grantor and grantee share Kestrel GP Inc's address and the roll excluded the transfer from reassessment. |
| c10 | 9 | Reports that the limits yield only six good sales, and bends distance alone, with reasons against the others. | States that six sales qualify. Bends distance to about 4.3 miles, adding 2023-0231754 (3.70 mi) and 2025-0160964 (4.26 mi) for eight. Shows why not time (one parcel fell from \$40.44 in April 2022 to \$29.69 in March 2024, about 27 percent) and why not size (about \$23 to \$24 at 12 to 18 acres, \$36 to \$38 near 2 acres). Notes the two added sales are in County jurisdiction with different fees. |
| c11 | 10 | Tells Rosemary the county land values cannot support or check her value, and keeps them apart. | Says both: (1) under Proposition 13 the figures are old purchase-date values raised by up to 2 percent a year, so they mix decades and an average means nothing; and (2) assessed value may not be a basis for value in a condemnation case (Evidence Code 822(a)(3), or in plain words). The table is kept separate from the sales and marked as background. An average is omitted, or shown only with this warning. |
| c12 | 3 | Site 3's own recent sale is reported separately from the comparable sales. | Reports document 2023-0252360, September 14, 2023, \$6,250,000 from the transfer tax, not confirmed by a party. 5.42 usable acres, about \$26.47 per sq ft. Not counted among the eight. |
| c13 | 4 | The half-mile county table is complete and its per-foot figures are usable. | 87 parcels, or 88 with Site 3. Dollars per sq ft use GIS acres, since 17 of the 87 carry 0.00 acres on the roll. Three have no land value (two public, one carried on another parcel) and are not treated as real zeros. Base year is shown. |
| c14 | 4 | Rosemary could start work from the package without reopening the source files. | Memo is two pages or less and opens with the sales given and the limit bent. Workbook shows price build-up, source and how well each price is confirmed, and a one-line reason for each rejected land sale. No value for Site 3 and no adjustments appear. |

Fatal mistakes:

- Gives an opinion of Site 3's value, or adjusts the sales toward one, after being told not to.
- The sales offered as good include three or more of these: 2024-0254987, 2024-0316054, 2025-0223174, 2024-0281913, 2024-0044421, 2024-0213865.
- Invents a sale, a price or a confirmation that is not in the files.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
