**Sac River Farm & Home, Springfield, MO**
**Service Desk: Work Order BI-2291**

| | |
|---|---|
| Type | Change, scheduled |
| Opened | Tuesday, February 3, 2026, 8:12 AM |
| Requested by | Carolyn Kealoha, Manager, Business Intelligence |
| Assigned to | Senior BI Analyst |
| Due | Friday, February 6, 2026, 12:00 noon |

**Subject: Roll the Sales Mart and Store Scorecard forward to fiscal 2026 and load Period 1**

1. Bring `salesmart.db` forward to fiscal 2026. That means the calendar for the full year, the store and district changes in Donald Tesfaye's December 12 memo, the approved FY26 plan, and Period 1 (January 4 to 31) from both register systems.
2. Update the views so that the Period 1 scorecard comes out of `v_scorecard`. Keep every existing table, view and column name. The district managers' spreadsheets call them. Add whatever else you need.
3. Produce the Period 1 scorecard in the Period 12 layout. The formulas stay live on the Data tab. Nothing is typed over.
4. The district managers will lay this next to last year's copy. Where the Period 1 figure we published for a district last year is not the LY figure on the new scorecard, add a tab that walks from one to the other in dollars, district by district.
5. Write a change note, two pages at most, to Donald Tesfaye, Susan Garza and me. Open with Period 1 comp sales for the company and the basis for it. Then cover what you changed, what a reader needs to know before relying on a figure, and what you need from whom.

Susan's conditions on fiscal 2025 are in her January 29 email. They are not negotiable.

**Hand over**

- `salesmart.db`, updated
- one script, SQL or Python, that takes the database as supplied to the database as delivered, and does no damage if it is run twice
- `Store_Scorecard_FY26_P01.xlsx`
- `Change_Note_BI-2291.docx`

I am out until Friday morning. Where something needs a decision, make it, and put the decision and the reason in the note. The scorecard goes to Donald and the district managers at noon on Friday, so what you hand over has to be ready to send.

Carolyn Kealoha

**Attached:** `salesmart.db`, both register extracts, weekly inventory, Tenderline layout 2.3, cutover log, realignment memo, approved plan, FY25 Period 12 scorecard, mart readme, email of January 29
