# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Business\_cards\_wk\_2026-10-12.jpg

[Open the file](inputs/Business_cards_wk_2026-10-12.jpg) · picture, 417 KB

Picture, 1700 x 2200 pixels (417 KB).

## CRM\_entry\_guide.docx

[Open the file](inputs/CRM_entry_guide.docx) · Word document, 38 KB

Tierra Blanca Shredding & Records, Amarillo. Rev. June 2026, D. Mensah

#### Import file

- One row per record. Only send records that are new or changed.

- UPDATE: give the record's ID and fill in just the fields that change. A blank cell leaves the field alone. Type \[CLEAR\] to empty a field.

- NEW: fill in everything you know. Number new records NEW-A1, NEW-A2 (accounts), NEW-C1 (contacts), NEW-O1 (opportunities), and use those numbers wherever another tab points to the record. Leave Activity ID blank.

- Dates as mm/dd/yyyy. Phones as (806) 555-0100. Picklist values exactly as they are on the Picklists tab.

- A filled cell replaces the whole field. For Service Notes, carry forward what is already there and add to it.

#### Accounts

- One account per service location. Extra locations point to the first one in Parent Account ID. Name them Company - Location.

- Check the name, address and phone before adding an account. If a company changes its name, update the account it has and put the old name in AKA / Former Name.

- Duplicates: keep the lower ID. On the other one set Type to Duplicate and put the ID you are keeping in Merge Into ID. Activities follow the merge. Contacts and opportunities do not, so change their Account ID. Put the correct name and phone on the one you keep.

- Type becomes Customer when we have a signed agreement.

- Containers, frequency, route day, rate and service address follow the dispatch log. Enter the new value once it is in the log. If it takes effect after the load date, put the change and its date in Service Notes, for example "Every 4 Weeks eff 11/02/2026".

- Stopped service: enter the final pickup date in Service End Date and leave the rest. Month-end processing changes the Type to Former Customer.

- Current Vendor is who handles a prospect's paper now. In-House covers their own shredder, a burn barrel and the like. None means it goes in the trash.

#### Contacts

- Add everyone who decides, pays, or is our regular contact, even if you only have a name.

- Never delete a contact. If someone leaves, set Status to Left and Primary to N. If they turn up at another company, add them there as a new contact.

- One Primary per account.

- Email Opt-Out is Y for anyone who asks off mass e-mail.

#### Opportunities

Open one when a person who decides or buys has told us about a need. A cold stop with no need discussed is an activity only. Work a customer approves on the spot still gets one, entered as Closed Won.

| **Stage**   | **Use it when**                                                                                         |
|-------------|---------------------------------------------------------------------------------------------------------|
| Qualify     | There is a need, and we have not seen the site yet.                                                     |
| Site Walk   | We have walked the site and settled containers and frequency. No written price yet.                     |
| Quoted      | The customer has our price in writing.                                                                  |
| Verbal      | The decision maker said yes. Agreement is out for signature.                                            |
| Closed Won  | Signed agreement in hand, or approval for a purge or an add-on.                                         |
| Closed Lost | They said no, went elsewhere, or we stopped. Loss Reason is required. Fill in Competitor if one got it. |

| **Opp Type**          | **Amount**                                                                  |
|-----------------------|-----------------------------------------------------------------------------|
| New Scheduled Service | Rate per stop x stops per year                                              |
| Renewal               | New rate per stop x stops per year                                          |
| Add-On                | Increase in rate per stop x stops per year                                  |
| Purge                 | Boxes x price per box. Change it to the billed amount when the job is done. |
| Storage               | Boxes x monthly price x 12                                                  |

Stops per year: Weekly 52, Every 2 Weeks 26, Every 4 Weeks 13, Every 8 Weeks 6.5.

- A cut in service is not an opportunity. Change the account and log the conversation.

- Close Date is the day the customer expects to decide. Once closed, it is the day we won or lost it.

- Every open opportunity has a Next Step and a Next Step Date. Clear both when it closes.

#### Activities

- Log every visit, call, voicemail and one-to-one e-mail with a customer or prospect. An e-mail exchange on the same day is one activity. A visit and an e-mail are two.

- A stop where nobody was there and nothing was left is not logged. Dispatch entries and messages between us are not logged.

- Tie it to the person you dealt with, and to the opportunity if there is one.

- Notes: one to three sentences. What they told us, what we agreed, what happens next. A customer can ask to see their record, so write it that way and leave out health, family and opinions.

- Follow-Up Date if we promised or planned one.

## CRM\_export\_Pierce\_2026-10-16.xlsx

[Open the file](inputs/CRM_export_Pierce_2026-10-16.xlsx) · Excel workbook, 42 KB

**Sheet: Accounts**

| Account ID | Account Name | AKA / Former Name | Parent Account ID | Type | Industry | Service Address | City | State | ZIP | Main Phone | Billing Email | PO Required | Frequency | Route Day | Consoles |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A-1001 | Bar Nothing Trailer Finance |   |   | Prospect | Other Professional | 7200 Canyon Dr | Amarillo | TX | 79110 | (806) 555-1367 |   | N |   |   |   |
| A-1002 | La Mesa Verde Apartments |   |   | Former Customer | Property Management | 6503 W Amarillo Blvd | Amarillo | TX | 79106 | (806) 555-6151 |   | N |   |   |   |
| A-1003 | Palo Blanco State Bank - Main |   |   | Customer | Banking | 701 S Tyler St | Amarillo | TX | 79101 | (806) 555-2300 | ap@paloblancostate.com | Y | Weekly | Thu | 3 |
| A-1004 | Palo Blanco State Bank - Georgia St |   | A-1003 | Customer | Banking | 4310 S Georgia St | Amarillo | TX | 79110 | (806) 555-2340 | ap@paloblancostate.com | Y | Weekly | Thu | 2 |
| A-1005 | Palo Blanco State Bank - Western St |   | A-1003 | Customer | Banking | 3425 S Western St | Amarillo | TX | 79109 | (806) 555-2360 | ap@paloblancostate.com | Y | Weekly | Thu | 2 |
| A-1006 | Palo Blanco State Bank - Canyon |   | A-1003 | Customer | Banking | 1904 4th Ave | Canyon | TX | 79015 | (806) 555-2380 | ap@paloblancostate.com | Y | Weekly | Tue | 2 |
| A-1008 | Swisher Plains Co-op |   |   | Customer | Agriculture | 701 N US Hwy 87 | Tulia | TX | 79088 | (806) 555-3916 | billing@swisherplains.coop | N | Every 8 Weeks | Tue | 0 |
| A-1011 | Harvester Regional Credit Union |   |   | Customer | Banking | 1519 N Hobart St | Pampa | TX | 79065 | (806) 555-9353 | office@harvesterrcu.org | Y | Every 2 Weeks | Mon | 2 |
| A-1012 | Bonham Street Pediatrics |   |   | Prospect | Medical | 3501 S Bonham St | Amarillo | TX | 79110 | (806) 555-7960 |   | N |   |   |   |
| A-1013 | Rolling Hills HR Solutions |   |   | Customer | Staffing | 2505 Lakeview Dr Ste 300 | Amarillo | TX | 79109 | (806) 555-8960 | office@rollinghillshr.com | N | Every 2 Weeks | Tue | 2 |
| A-1014 | Bluestem Family Dental |   |   | Customer | Dental | 2714 Wolflin Ave | Amarillo | TX | 79109 | (806) 555-3162 | office@bluestemdental.com | N | Every 4 Weeks | Wed | 1 |
| A-1015 | Amarillo Plains Surgery Center |   |   | Customer | Medical | 1400 Wallace Blvd | Amarillo | TX | 79106 | (806) 555-1906 | office@amaplainssurgery.com | N | Weekly | Wed | 4 |
| A-1016 | Hereford Grain Exchange |   |   | Customer | Agriculture | 414 N Progressive Rd | Hereford | TX | 79045 | (806) 555-4635 | ap@herefordgrainex.com | N | Every 8 Weeks | Fri | 1 |
| A-1017 | Pampa Draw Counseling Center |   |   | Customer | Medical | 408 W Kingsmill Ave | Pampa | TX | 79065 | (806) 555-1443 | ap@pampadraw.org | N | Every 8 Weeks | Mon | 1 |
| A-1018 | Sod House Title Co |   |   | Customer | Title &amp; Escrow | 3607 SW 45th Ave Ste 110 | Amarillo | TX | 79109 | (806) 555-4470 | mdunn@sodhousetitle.com | N | Every 2 Weeks | Wed | 2 |
| A-1019 | Bushland Crossing Dental |   |   | Customer | Dental | 18100 W Interstate 40 | Amarillo | TX | 79124 | (806) 555-1423 | billing@bushlanddental.com | N | Every 4 Weeks | Wed | 1 |
| A-1020 | Hutchinson Plains Title |   |   | Customer | Title &amp; Escrow | 612 N Deahl St | Borger | TX | 79007 | (806) 555-4885 | office@hutchplainstitle.com | N | Every 4 Weeks | Mon | 2 |
| A-1021 | Rimrock Physical Therapy - Amarillo |   |   | Customer | Medical | 6014 SW 34th Ave | Amarillo | TX | 79109 | (806) 555-7700 | billing@rimrockpt.com | N | Every 4 Weeks | Thu | 2 |
| A-1022 | Window on the Plains Dental |   |   | Customer | Dental | 1017 S Bliss Ave | Dumas | TX | 79029 | (806) 555-8670 | office@windowplainsdental.com | N | Every 4 Weeks | Wed | 1 |
| A-1023 | Haverty Law Firm PC |   |   | Customer | Legal | 1001 S Fillmore St Ste 700 | Amarillo | TX | 79101 | (806) 555-6707 | billing@havertylaw.com | N | Every 2 Weeks | Thu | 2 |
| A-1024 | Polk Street Title |   |   | Customer | Title &amp; Escrow | 1500 S Polk St | Amarillo | TX | 79101 | (806) 555-2798 | office@polkstreettitle.com | N | Every 2 Weeks | Wed | 2 |
| A-1026 | Sandhill Hospice |   |   | Customer | Home Health &amp; Hospice | 7106 SW 9th Ave | Amarillo | TX | 79106 | (806) 555-5210 | accounting@sandhillhospice.org | N | Every 2 Weeks | Thu | 1 |
| A-1027 | Hillside Internal Medicine |   |   | Customer | Medical | 6200 Hillside Rd | Amarillo | TX | 79109 | (806) 555-6340 | office@hillsideim.com | N | Every 2 Weeks | Tue | 3 |
| A-1028 | Lone Wolf Trucking &amp; Logistics |   |   | Customer | Retail / Other | 8700 E Interstate 40 | Amarillo | TX | 79118 | (806) 555-6754 | billing@lonewolflogistics.com | N | Every 4 Weeks | Thu | 0 |
| A-1029 | Cita Canyon ISD |   |   | Prospect | Education | 1805 5th Ave | Canyon | TX | 79015 | (806) 555-6120 |   | N |   |   |   |
| A-1030 | Blankenship &amp; Sons CPAs |   |   | Customer | Accounting | 125 E Park Ave | Hereford | TX | 79045 | (806) 555-1229 | ap@blankenshipcpas.com | N | Every 4 Weeks | Fri | 1 |
| A-1031 | Moore Plains Family Clinic |   |   | Customer | Medical | 224 E 2nd St | Dumas | TX | 79029 | (806) 555-3614 | ap@mooreplainsfc.com | N | Every 4 Weeks | Wed | 2 |
| A-1032 | Rita Blanca Home Care |   |   | Customer | Home Health &amp; Hospice | 1402 Tennessee Blvd | Dalhart | TX | 79022 | (806) 555-5417 | ap@ritablancahc.com | N | Every 4 Weeks | Wed | 1 |
| A-1033 | Mirasol Home Health |   |   | Customer | Home Health &amp; Hospice | 1616 S Kentucky St Ste B-150 | Amarillo | TX | 79102 | (806) 555-8145 | gstroud@mirasolhh.com | N | Every 4 Weeks | Wed | 2 |
| A-1034 | Northgate Skilled Nursing |   |   | Customer | Medical | 2400 N Hughes St | Amarillo | TX | 79107 | (806) 555-4835 | billing@northgatesnf.com | N | Every 2 Weeks | Tue | 2 |
| A-1035 | Paramount Pediatric Dentistry |   |   | Customer | Dental | 3611 Paramount Blvd | Amarillo | TX | 79109 | (806) 555-1702 | billing@paramountpeddental.com | N | Every 4 Weeks | Tue | 1 |
| A-1036 | Frio Draw Feeders |   |   | Prospect | Agriculture | 2650 FM 1057 | Hereford | TX | 79045 | (806) 555-2044 |   | N |   |   |   |
| A-1037 | Teckla Chiropractic |   |   | Former Customer | Medical | 6112 SW 33rd Ave | Amarillo | TX | 79109 | (806) 555-8288 |   | N |   |   |   |
| A-1038 | Quail Run Urgent Care |   |   | Customer | Medical | 5807 S Coulter St | Amarillo | TX | 79119 | (806) 555-9018 | dfallon@quailrunuc.com | N | Weekly | Thu | 3 |
| A-1039 | Frying Pan Title &amp; Abstract |   |   | Customer | Title &amp; Escrow | 1414 23rd St | Canyon | TX | 79015 | (806) 555-2315 | ap@fryingpantitle.com | N | Every 4 Weeks | Tue | 2 |
| A-1040 | Westover Family Eyecare |   |   | Prospect | Medical | 7600 SW 45th Ave | Amarillo | TX | 79119 | (806) 555-1289 |   | N |   |   |   |
| A-1041 | Haskett &amp; Boyle CPAs |   |   | Customer | Accounting | 1501 4th Ave | Canyon | TX | 79015 | (806) 555-6604 | office@haskettboyle.com | N | Every 4 Weeks | Tue | 2 |
| A-1042 | Ten Mile Feedyard |   |   | Prospect | Agriculture | 4400 US Hwy 60 | Hereford | TX | 79045 | (806) 555-5207 |   | N |   |   |   |
| A-1043 | Yellow City Bookkeeping |   |   | Customer | Accounting | 2815 Civic Cir | Amarillo | TX | 79109 | (806) 555-2804 | ap@yellowcitybooks.com | N | Every 4 Weeks | Wed | 1 |
| A-1044 | Amistad Insurance Group |   |   | Customer | Insurance | 4211 Interstate 40 W Ste 204 | Amarillo | TX | 79106 | (806) 555-3381 | ap@amistadins.com | N | Every 4 Weeks | Tue | 1 |
| A-1045 | Delaney Home Mortgage |   |   | Former Customer | Banking | 4140 Business Park Dr | Amarillo | TX | 79110 | (806) 555-8597 |   | N |   |   |   |
| A-1046 | Escarpment Wealth Advisors |   |   | Prospect | Other Professional | 1 Medical Dr | Amarillo | TX | 79106 | (806) 555-5264 |   | N |   |   |   |
| A-1047 | Caliche Ridge Energy Services |   |   | Customer | Energy | 1120 S Cedar St | Borger | TX | 79007 | (806) 555-7258 | invoices@calicheridge.com | Y | On Call |   | 0 |
| A-1049 | Cross Bar Staffing |   |   | Customer | Staffing | 2201 Civic Cir Ste 600 | Amarillo | TX | 79109 | (806) 555-1907 | voakley@crossbarstaffing.com | N | Every 4 Weeks | Wed | 1 |
| A-1050 | Georgia Street Pharmacy |   |   | Customer | Retail / Other | 2620 S Georgia St | Amarillo | TX | 79109 | (806) 555-2793 | billing@georgiastrx.com | N | Every 2 Weeks | Wed | 1 |
| A-1051 | Sixth Avenue Antiques Mall |   |   | Former Customer | Retail / Other | 2912 SW 6th Ave | Amarillo | TX | 79106 | (806) 555-1568 |   | N |   |   |   |
| A-1052 | Yucca Family Medicine |   |   | Customer | Medical | 540 W 15th St | Hereford | TX | 79045 | (806) 555-2271 | tbaca@yuccafm.com | N | Weekly | Fri | 4 |
| A-1053 | Northwest Kidney Associates |   |   | Prospect | Medical | 7300 Wallace Blvd | Amarillo | TX | 79106 | (806) 555-1920 |   | N |   |   |   |
| A-1054 | Castro Plains Clinic |   |   | Customer | Medical | 305 NW 5th St | Dimmitt | TX | 79027 | (806) 555-6666 | billing@castroplains.com | N | Every 4 Weeks | Fri | 2 |
| A-1055 | Briggs Ledbetter PLLC |   |   | Customer | Legal | 600 S Tyler St Ste 1510 | Amarillo | TX | 79101 | (806) 555-3040 | ntidwell@briggsledbetter.com | N | Every 2 Weeks | Thu | 2 |
| A-1056 | Whitaker Family Law |   |   | Customer | Legal | 801 S Harrison St | Amarillo | TX | 79101 | (806) 555-3374 | ap@whitakerfamlaw.com | N | Every 4 Weeks | Wed | 1 |
| A-1057 | XL Corner Insurance Agency |   |   | Customer | Insurance | 711 Denver Ave | Dalhart | TX | 79022 | (806) 555-1380 | billing@xlcornerins.com | N | Every 8 Weeks | Wed | 1 |
| A-1058 | Mesquite Dermatology |   |   | Customer | Medical | 1901 Port Ln | Amarillo | TX | 79106 | (806) 555-8832 | preyes@mesquitederm.com | N | Every 4 Weeks | Wed | 2 |
| A-1059 | Carson Plains Abstract |   |   | Customer | Title &amp; Escrow | 502 Main St | Panhandle | TX | 79068 | (806) 555-3713 | billing@carsonplainsabs.com | N | Every 8 Weeks | Mon | 1 |
| A-1060 | Eastridge Community Clinic |   |   | Prospect | Medical | 1811 N Eastern St | Amarillo | TX | 79107 | (806) 555-7640 |   | N |   |   |   |
| A-1061 | Stratton Seed &amp; Grain |   |   | Customer | Agriculture | 901 S Dumas Ave | Dumas | TX | 79029 | (806) 555-4925 | rhatch@strattonseed.com | N | Every 4 Weeks | Wed | 1 |
| A-1062 | Prairie Star Charter School |   |   | Prospect | Education | 5100 SW 48th Ave | Amarillo | TX | 79109 | (806) 555-2272 |   | N |   |   |   |
| A-1064 | Plemons Eye Center |   |   | Prospect | Medical | 208 W 10th St | Borger | TX | 79007 | (806) 555-7366 |   | N |   |   |   |
| A-1065 | Mustang Draw Realty |   |   | Prospect | Property Management | 2500 4th Ave | Canyon | TX | 79015 | (806) 555-2635 |   | N |   |   |   |

… (26 more rows and more columns in the original file)

**Sheet: Contacts**

| Contact ID | Account ID | First Name | Last Name | Title | Role | Phone | Ext | Mobile | Email | Primary | Email Opt-Out | Status | Contact Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C-3003 | A-1003 | Walt | Embry | VP Operations | Decision Maker | (806) 555-2304 |   |   | wembry@paloblancostate.com | Y | N | Active |   |
| C-3004 | A-1003 | Cindy | Lomax | Accounts Payable | Billing/AP | (806) 555-2311 |   |   | clomax@paloblancostate.com | N | N | Active |   |
| C-3006 | A-1004 | Janelle | Ruiz | Branch Manager | Day-to-Day | (806) 555-2340 |   |   | jruiz@paloblancostate.com | Y | N | Active |   |
| C-3008 | A-1005 | Mark | Tillery | Branch Manager | Day-to-Day | (806) 555-2360 |   |   | mtillery@paloblancostate.com | Y | N | Active |   |
| C-3010 | A-1006 | Susan | Hoyt | Branch Manager | Day-to-Day | (806) 555-2380 |   |   | shoyt@paloblancostate.com | Y | N | Active |   |
| C-3011 | A-1014 | Tammy | Rudd | Office Manager | Day-to-Day | (806) 555-3162 |   |   | tammy@bluestemdental.com | Y | N | Active |   |
| C-3014 | A-1014 | Alan | Nunn | Owner, DDS | Decision Maker | (806) 555-3162 |   |   | drnunn@bluestemdental.com | N | N | Active |   |
| C-3015 | A-1018 | Marcy | Dunn | Escrow Officer / Office Manager | Decision Maker | (806) 555-4470 |   | (806) 555-1288 | mdunn@sodhousetitle.com | Y | N | Active |   |
| C-3018 | A-1021 | Erik | Strand | Owner, DPT | Decision Maker | (806) 555-7700 |   |   | estrand@rimrockpt.com | N | N | Active |   |
| C-3021 | A-1021 | Lacey | Moya | Clinic Manager | Day-to-Day | (806) 555-7700 | 12 |   | lmoya@rimrockpt.com | Y | N | Active |   |
| C-3023 | A-1026 | Madison | Campbell | Director of Compliance | Decision Maker | (806) 555-5214 |   |   | mcampbell@sandhillhospice.org | Y | N | Active |   |
| C-3026 | A-1026 | Arlene | Bost | Bookkeeper | Billing/AP | (806) 555-5210 |   |   | accounting@sandhillhospice.org | N | N | Active |   |
| C-3028 | A-1029 | Rachel | Ramos | Business Manager | Decision Maker | (806) 555-6122 |   |   | rramos@citacanyonisd.org | Y | N | Active |   |
| C-3029 | A-1033 | Gwen | Stroud | Administrator | Decision Maker | (806) 555-8145 |   | (806) 555-8190 | gstroud@mirasolhh.com | Y | N | Active |   |
| C-3030 | A-1036 | Darla | Voss | Bookkeeper | Day-to-Day | (806) 555-2044 |   |   |   | Y | N | Active |   |
| C-3031 | A-1038 | Denise | Fallon | Practice Manager | Decision Maker | (806) 555-9018 |   |   | dfallon@quailrunuc.com | Y | N | Active |   |
| C-3032 | A-1041 | Neil | Haskett | Partner, CPA | Decision Maker | (806) 555-6604 | 101 |   | nhaskett@haskettboyle.com | Y | N | Active |   |
| C-3033 | A-1041 | Elaine | Foss | Firm Administrator | Day-to-Day | (806) 555-6604 | 104 |   | efoss@haskettboyle.com | N | N | Active |   |
| C-3034 | A-1044 | Lupe | Ortega | Office Manager | Decision Maker | (806) 555-3381 |   |   | lortega@amistadins.com | Y | N | Active |   |
| C-3035 | A-1047 | Dale | Pruitt | Office Manager | Decision Maker | (806) 555-7258 | 11 | (806) 555-0917 | dpruitt@calicheridge.com | Y | N | Active |   |
| C-3036 | A-1049 | Vince | Oakley | Branch Manager | Decision Maker | (806) 555-1907 |   |   | voakley@crossbarstaffing.com | Y | N | Active |   |
| C-3037 | A-1052 | Teresa | Baca | Practice Administrator | Decision Maker | (806) 555-2271 |   |   | tbaca@yuccafm.com | Y | N | Active |   |
| C-3040 | A-1055 | Nora | Tidwell | Firm Administrator | Decision Maker | (806) 555-3044 |   |   | ntidwell@briggsledbetter.com | Y | N | Active |   |
| C-3041 | A-1058 | Paula | Reyes | Office Manager | Decision Maker | (806) 555-8832 |   |   | preyes@mesquitederm.com | Y | N | Active |   |
| C-3042 | A-1061 | Cody | Stratton | General Manager | Decision Maker | (806) 555-4925 |   | (806) 555-4960 | cody@strattonseed.com | Y | N | Active |   |
| C-3044 | A-1061 | Ron | Hatch | Accounts Payable | Billing/AP | (806) 555-4925 | 3 |   | rhatch@strattonseed.com | N | N | Active |   |
| C-3045 | A-1064 | Carla | Stubbs | Office Manager | Decision Maker | (806) 555-7366 |   |   | cstubbs@plemonseye.com | Y | N | Active |   |
| C-3046 | A-1067 | Jo Beth | Carr | Office Manager | Decision Maker | (806) 555-9275 |   |   | jcarr@llanovistapeds.com | Y | N | Active |   |
| C-3047 | A-1070 | Curtis | Vogel | Practice Administrator | Decision Maker | (806) 555-9652 |   |   | cvogel@sunsetbonejoint.com | Y | N | Active |   |
| C-3048 | A-1073 | Greg | Sillman | Broker / Manager | Decision Maker | (806) 555-6418 |   |   | greg@olsenparkpm.com | Y | N | Active |   |
| C-3049 | A-1076 | Lorena | Tafoya | Operations | Decision Maker | (806) 555-2709 |   |   |   | Y | N | Active |   |
| C-3051 | A-1079 | Norm | Aldridge | Office Manager | Day-to-Day | (806) 555-7540 |   |   |   | Y | N | Active |   |
| C-3054 | A-1083 | Patty | Wilcox | Office Manager | Decision Maker | (806) 555-4133 |   |   | pwilcox@dumashearing.com | Y | N | Active |   |
| C-3055 | A-1087 | Hector | Murphy | Office Manager | Decision Maker | (806) 555-2050 |   |   |   | Y | N | Active |   |
| C-3057 | A-1001 | Karen | Fry | Operations Manager | Decision Maker | (806) 555-1367 |   |   | karen@barnothingfinance.com | Y | N | Active |   |
| C-3060 | A-1002 | Rosa | Upshaw | Property Manager | Day-to-Day | (806) 555-6151 | 201 |   | rosa@lamesaverdeapts.com | Y | N | Active |   |
| C-3061 | A-1008 | Glen | McAdoo | Office Manager | Decision Maker | (806) 555-3916 |   | (806) 555-6967 | gmcadoo@swisherplains.coop | Y | N | Active |   |
| C-3062 | A-1008 | Sheila | Zamora | Bookkeeper | Billing/AP | (806) 555-3916 |   |   | sheila@swisherplains.coop | N | N | Active |   |
| C-3063 | A-1011 | Leticia | Irvin | Operations Manager | Day-to-Day | (806) 555-9353 | 2 |   | leticia@harvesterrcu.org | Y | N | Active |   |
| C-3064 | A-1012 | Bruce | Chavira | Practice Manager | Decision Maker | (806) 555-7960 |   | (806) 555-9676 |   | Y | N | Active |   |
| C-3065 | A-1013 | Trina | Dockery | Branch Manager | Decision Maker | (806) 555-8960 |   |   | trina@rollinghillshr.com | Y | N | Active |   |
| C-3067 | A-1015 | Dora | Wiggins | Practice Manager | Day-to-Day | (806) 555-1906 |   |   | dora@amaplainssurgery.com | Y | N | Active |   |
| C-3070 | A-1016 | Felicia | Trejo | Office Manager | Decision Maker | (806) 555-4635 |   |   | felicia@herefordgrainex.com | Y | N | Active |   |
| C-3071 | A-1016 | Bonnie | Nolan | Bookkeeper | Billing/AP | (806) 555-4635 |   |   | bonnie@herefordgrainex.com | N | N | Active |   |
| C-3074 | A-1017 | Wade | Nance | Practice Manager | Day-to-Day | (806) 555-1443 | 201 |   | wnance@pampadraw.org | Y | N | Active |   |
| C-3075 | A-1017 | Leon | Duarte | Billing Coordinator | Billing/AP | (806) 555-1443 |   |   | leon@pampadraw.org | N | N | Active |   |
| C-3076 | A-1019 | Jerry | Orozco | Office Manager | Decision Maker | (806) 555-1423 |   |   | jerry@bushlanddental.com | Y | N | Active |   |
| C-3079 | A-1020 | Clint | Lujan | Office Manager | Decision Maker | (806) 555-4885 | 2 | (806) 555-8255 | clint@hutchplainstitle.com | Y | N | Active |   |
| C-3081 | A-1022 | Chad | Tovar | Office Manager | Decision Maker | (806) 555-8670 | 201 |   | chad@windowplainsdental.com | Y | N | Active |   |
| C-3084 | A-1022 | Nelda | Ybarra | Front Desk Lead | Day-to-Day | (806) 555-8670 |   |   | nelda@windowplainsdental.com | N | N | Active |   |
| C-3087 | A-1023 | Pam | Abbott | Firm Administrator | Decision Maker | (806) 555-6707 | 201 |   | pabbott@havertylaw.com | Y | N | Active |   |
| C-3090 | A-1023 | Monica | Whisenhunt | Paralegal | Day-to-Day | (806) 555-6707 |   |   | mwhisenhunt@havertylaw.com | N | N | Active |   |
| C-3092 | A-1024 | Norma | Rasberry | Office Manager | Day-to-Day | (806) 555-2798 |   | (806) 555-5177 | norma@polkstreettitle.com | Y | N | Active |   |
| C-3093 | A-1027 | Tammi | Lomeli | Practice Manager | Day-to-Day | (806) 555-6340 |   | (806) 555-4666 | tlomeli@hillsideim.com | Y | N | Active |   |
| C-3094 | A-1028 | Vernon | Pickett | Office Manager | Day-to-Day | (806) 555-6754 | 14 | (806) 555-8943 | vernon@lonewolflogistics.com | Y | N | Active |   |
| C-3096 | A-1028 | Elena | Maddox | Bookkeeper | Billing/AP | (806) 555-6754 |   |   | emaddox@lonewolflogistics.com | N | N | Active |   |
| C-3099 | A-1030 | Veronica | Hinkle | Office Manager | Decision Maker | (806) 555-1229 | 201 |   | vhinkle@blankenshipcpas.com | Y | N | Active |   |
| C-3101 | A-1030 | Tonya | Yarbrough | Partner, CPA | Day-to-Day | (806) 555-1229 |   |   | tonya@blankenshipcpas.com | N | N | Active |   |
| C-3102 | A-1031 | Steve | Pruett | Practice Manager | Decision Maker | (806) 555-3614 |   | (806) 555-8663 | steve@mooreplainsfc.com | Y | N | Active |   |

… (51 more rows in the original file)

**Sheet: Opportunities**

| Opp ID | Account ID | Opp Name | Opp Type | Stage | Amount | Close Date | Next Step | Next Step Date | Loss Reason | Competitor | Created | Owner |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| O-2158 | A-1065 | Mustang Draw Realty - New Scheduled Service | New Scheduled Service | Closed Lost | 546 | 2026-08-28 |   |   | No Need |   | 2026-07-08 | Luz Pierce |
| O-2160 | A-1086 | Loop 335 Auto Group - New Scheduled Service | New Scheduled Service | Closed Lost | 1508 | 2026-09-18 |   |   | Price | Vaultline | 2026-07-14 | Luz Pierce |
| O-2163 | A-1064 | Plemons Eye Center - New Scheduled Service | New Scheduled Service | Quoted | 1092 | 2026-10-16 | Call Carla Stubbs for a decision | 2026-10-13 |   |   | 2026-07-21 | Luz Pierce |
| O-2166 | A-1027 | Hillside Internal Medicine - Add-On | Add-On | Closed Won | 416 | 2026-08-06 |   |   |   |   | 2026-07-30 | Luz Pierce |
| O-2168 | A-1030 | Blankenship &amp; Sons CPAs - Purge | Purge | Closed Won | 364 | 2026-08-14 |   |   |   |   | 2026-07-31 | Luz Pierce |
| O-2171 | A-1012 | Bonham Street Pediatrics - New Scheduled Service | New Scheduled Service | Quoted | 754 | 2026-10-30 | Follow up on the quote | 2026-10-22 |   |   | 2026-08-04 | Luz Pierce |
| O-2174 | A-1078 | Plaza Reina Dental - New Scheduled Service | New Scheduled Service | Verbal | 546 | 2026-10-23 | Pick up the signed agreement | 2026-10-21 |   |   | 2026-08-11 | Luz Pierce |
| O-2177 | A-1088 | Medi Park Imaging - Add-On | Add-On | Closed Won | 416 | 2026-09-03 |   |   |   |   | 2026-08-13 | Luz Pierce |
| O-2179 | A-1026 | Sandhill Hospice - Renewal | Renewal | Quoted | 1742 | 2026-10-30 | Call Madison Campbell on the renewal | 2026-10-19 |   |   | 2026-09-01 | Luz Pierce |
| O-2182 | A-1062 | Prairie Star Charter School - Purge | Purge | Quoted | 510 | 2026-11-13 | Call after their board meeting | 2026-11-10 |   |   | 2026-08-17 | Luz Pierce |
| O-2184 | A-1083 | Dumas Hearing &amp; Balance - New Scheduled Service | New Scheduled Service | Quoted | 546 | 2026-10-30 | Call Patty Wilcox | 2026-10-12 |   |   | 2026-08-18 | Luz Pierce |
| O-2186 | A-1053 | Northwest Kidney Associates - New Scheduled Service | New Scheduled Service | Site Walk | 2340 | 2026-11-20 | Send the quote | 2026-10-23 |   |   | 2026-08-20 | Luz Pierce |
| O-2188 | A-1067 | Llano Vista Pediatrics - New Scheduled Service | New Scheduled Service | Quoted | 754 | 2026-10-16 | Call Jo Beth Carr for a decision | 2026-10-12 |   |   | 2026-08-25 | Luz Pierce |
| O-2190 | A-1073 | Olsen Park Property Management - New Scheduled Service | New Scheduled Service | Qualify | 546 | 2026-11-13 | Call Greg Sillman about what they print | 2026-10-12 |   |   | 2026-08-27 | Luz Pierce |
| O-2193 | A-1066 | Garrison Oilfield Supply - New Scheduled Service | New Scheduled Service | Qualify | 780 | 2026-12-04 | Set a time to walk the office | 2026-10-26 |   |   | 2026-09-02 | Luz Pierce |
| O-2195 | A-1029 | Cita Canyon ISD - Purge | Purge | Quoted | 720 | 2026-10-23 | Stop by and confirm the box count | 2026-10-13 |   |   | 2026-09-08 | Luz Pierce |
| O-2197 | A-1070 | Sunset Bone &amp; Joint - New Scheduled Service | New Scheduled Service | Verbal | 1924 | 2026-10-16 | Get the signed agreement from Curtis Vogel | 2026-10-15 |   |   | 2026-09-10 | Luz Pierce |
| O-2199 | A-1042 | Ten Mile Feedyard - New Scheduled Service | New Scheduled Service | Qualify | 598 | 2026-12-11 | Stop in on next Hereford day | 2026-10-28 |   |   | 2026-09-11 | Luz Pierce |
| O-2201 | A-1044 | Amistad Insurance Group - Purge | Purge | Closed Won | 325 | 2026-10-02 |   |   |   |   | 2026-09-15 | Luz Pierce |
| O-2203 | A-1060 | Eastridge Community Clinic - New Scheduled Service | New Scheduled Service | Site Walk | 1508 | 2026-11-30 | Send the quote | 2026-10-22 |   |   | 2026-09-21 | Luz Pierce |
| O-2204 | A-1087 | Frio Draw Cattle Feeders LLC - New Scheduled Service | New Scheduled Service | Qualify | 598 | 2026-11-20 | Walk the office with Hector Murphy | 2026-10-14 |   |   | 2026-09-22 | Luz Pierce |
| O-2206 | A-1076 | Santa Fe Crossing Credit Union - New Scheduled Service | New Scheduled Service | Qualify | 1508 | 2026-12-18 | Walk the building with Lorena Tafoya | 2026-10-15 |   |   | 2026-09-24 | Luz Pierce |
| O-2207 | A-1023 | Haverty Law Firm PC - Purge | Purge | Quoted | 455 | 2026-10-30 | Call for the go-ahead | 2026-10-27 |   |   | 2026-09-25 | Luz Pierce |
| O-2209 | A-1049 | Cross Bar Staffing - Renewal | Renewal | Quoted | 546 | 2026-10-30 | Call Vince Oakley on the renewal | 2026-10-20 |   |   | 2026-09-28 | Luz Pierce |
| O-2210 | A-1040 | Westover Family Eyecare - New Scheduled Service | New Scheduled Service | Qualify | 546 | 2026-12-04 | Walk the office | 2026-10-29 |   |   | 2026-10-01 | Luz Pierce |
| O-2212 | A-1015 | Amarillo Plains Surgery Center - Storage | Storage | Quoted | 960 | 2026-11-06 | Call on the storage quote | 2026-10-26 |   |   | 2026-10-05 | Luz Pierce |

**Sheet: Activities**

| Activity ID | Date | Type | Account ID | Contact ID | Opp ID | Subject | Notes | Follow-Up Date | Owner |
|---|---|---|---|---|---|---|---|---|---|
| V-5611 | 2025-11-12 | Call | A-1036 | C-3030 |   | Cold call | Spoke with Darla Voss. Not interested at this time, try next year. |   | Luz Pierce |
| V-5615 | 2026-07-20 | Visit | A-1092 | C-3196 |   | Service check | Frank Tackett out. Left card and quick note with the front desk. |   | Luz Pierce |
| V-5617 | 2026-07-21 | Visit | A-1091 | C-3195 |   | Service check | Stopped in. Heather Stovall says service is fine, no changes. |   | Luz Pierce |
| V-5618 | 2026-07-21 | Call | A-1020 | C-3079 |   | Certificate copy | Auditor asked for proof of destruction for the spring. Sent the certificates. |   | Luz Pierce |
| V-5619 | 2026-07-22 | Visit | A-1018 | C-3015 |   | Service check | Marcy Dunn busy with closings. Console in closing room was full. |   | Luz Pierce |
| V-5620 | 2026-07-22 | Call | A-1091 | C-3195 |   | Certificates | Heather Stovall says certificates are going to spam. Asked her to whitelist the address. |   | Luz Pierce |
| V-5622 | 2026-07-22 | Call | A-1001 | C-3057 |   | Intro call | Karen Fry says they are under contract, not sure when it ends. Will look. |   | Luz Pierce |
| V-5626 | 2026-07-29 | Visit | A-1031 | C-3102 |   | Billing check | Steve Pruett confirmed we still have the right billing address. |   | Luz Pierce |
| V-5628 | 2026-07-30 | Visit | A-1021 | C-3021 |   | Service check | Lacey Moya happy with service. Mentioned Dr. Strand is looking at space in Canyon. |   | Luz Pierce |
| V-5629 | 2026-08-03 | Call | A-1020 | C-3079 |   | Certificate copy | Clint Lujan asked for another copy of last month's certificate. Emailed it. |   | Luz Pierce |
| V-5631 | 2026-08-03 | Call | A-1017 | C-3074 |   | Service check | Checked in by phone, all good. |   | Luz Pierce |
| V-5633 | 2026-08-03 | Visit | A-1039 | C-3114 |   | Service check | Asked about storage. They keep everything on site and plan to stay that way. |   | Luz Pierce |
| V-5637 | 2026-08-04 | Visit | A-1064 | C-3045 | O-2163 | Left quote, 1 console every 2 weeks | Dropped the written quote with Carla Stubbs, \$42/stop. Dr. Whitsitt has to approve. | 2026-08-20 | Luz Pierce |
| V-5638 | 2026-08-04 | Call | A-1019 | C-3076 |   | Certificate copy | Jerry Orozco asked for another copy of last month's certificate. Emailed it. |   | Luz Pierce |
| V-5642 | 2026-08-04 | Call | A-1080 | C-3173 |   | Follow-up call | Ignacio Jessup interested but the owner is traveling. |   | Luz Pierce |
| V-5644 | 2026-08-06 | Visit | A-1003 | C-3003 |   | Quarterly review | Met with Walt Embry. No changes. Certificates are going to the right person now. |   | Luz Pierce |
| V-5646 | 2026-08-06 | Visit | A-1016 | C-3070 |   | Service check | No complaints. Felicia Trejo likes the driver. |   | Luz Pierce |
| V-5647 | 2026-08-06 | Voicemail | A-1043 | C-3118 |   | Service check | Left message with Stan Colley, routine check-in. |   | Luz Pierce |
| V-5648 | 2026-08-06 | Call | A-1065 | C-3151 |   | Pricing question | Esther Burkett asked for pricing on one console. Wants to see it in person first. |   | Luz Pierce |
| V-5652 | 2026-08-06 | Visit | A-1062 | C-3148 |   | Walk-through | Walked the file room with Wanda Urias. About 30 boxes plus daily paper. |   | Luz Pierce |
| V-5656 | 2026-08-07 | Call | A-1034 | C-3109 |   | Certificate copy | Auditor asked for proof of destruction for the spring. Sent the certificates. |   | Luz Pierce |
| V-5657 | 2026-08-07 | Visit | A-1060 | C-3145 |   | Intro visit | Met Penny Valdez. Uses a small shredder at the front desk. |   | Luz Pierce |
| V-5658 | 2026-08-12 | Visit | A-1014 | C-3011 |   | Service check | Tammy Rudd says one console is enough. Asked about old charts in the closet, not ready yet. |   | Luz Pierce |
| V-5659 | 2026-08-12 | Call | A-1042 | C-3116 |   | Follow-up call | Called Mitch Acosta, not a good week. Try again later in the month. |   | Luz Pierce |
| V-5663 | 2026-08-13 | Visit | A-1055 | C-3040 |   | Service check | Nora Tidwell asked what we charge for box storage. Told her 40 cents a box per month. She will count. |   | Luz Pierce |
| V-5664 | 2026-08-14 | Visit | A-1050 | C-3122 |   | Invoice question | Reviewed the last invoice with Phil Vela. He had the old rate in his system. Cleared up. |   | Luz Pierce |
| V-5665 | 2026-08-17 | Visit | A-1015 | C-3067 |   | Staff reminder | Dropped off fresh 'what to shred' cards. |   | Luz Pierce |
| V-5666 | 2026-08-18 | Visit | A-1041 | C-3032 |   | Service check | Neil Haskett said they are talking with another firm about combining. Nothing to change yet. |   | Luz Pierce |
| V-5667 | 2026-08-18 | Visit | A-1028 | C-3094 |   | Invoice question | Reviewed the last invoice with Vernon Pickett. He had the old rate in his system. Cleared up. |   | Luz Pierce |
| V-5668 | 2026-08-18 | Visit | A-1075 | C-3168 |   | Console moved | Remodel in the back office. Console moved to the hallway, driver knows. |   | Luz Pierce |
| V-5669 | 2026-08-19 | Visit | A-1072 | C-3162 |   | Service check | Quarterly check-in. Two new hires, no extra paper yet. |   | Luz Pierce |
| V-5673 | 2026-08-20 | Voicemail | A-1064 | C-3045 | O-2163 | Quote follow-up | Left Carla a message asking where they are on the quote. | 2026-09-17 | Luz Pierce |
| V-5674 | 2026-08-20 | Call | A-1082 | C-3176 |   | Certificates | Janie Rhyne says certificates are going to spam. Asked her to whitelist the address. |   | Luz Pierce |
| V-5675 | 2026-08-20 | Visit | A-1011 | C-3063 |   | Signer added | Added second signer for pickup slips. |   | Luz Pierce |
| V-5679 | 2026-08-21 | Visit | A-1027 | C-3093 |   | Service check | Bin was only a third full. Tammi Lomeli wants to leave it as is through year end. |   | Luz Pierce |
| V-5680 | 2026-08-21 | Visit | A-1071 | C-3159 |   | Hard drive question | Asked if we take hard drives. Told Quentin Olivas yes, priced by the piece, no need right now. |   | Luz Pierce |
| V-5681 | 2026-08-26 | Visit | A-1052 | C-3037 |   | Service check | Teresa Baca says they start scanning charts this fall. Volume may drop. |   | Luz Pierce |
| V-5683 | 2026-08-26 | Call | A-1084 | C-3177 |   | Pickup calendar | Tony Villa asked for pickup dates through December. Emailed the list. |   | Luz Pierce |
| V-5685 | 2026-08-26 | Visit | A-1028 | C-3094 |   | Service check | Vernon Pickett out. Left card and quick note with the front desk. |   | Luz Pierce |
| V-5687 | 2026-08-27 | Call | A-1073 | C-3048 | O-2190 | Intro call | Greg Sillman not sure how much paper they have left after the software change. Asked for a call in October. | 2026-10-12 | Luz Pierce |
| V-5688 | 2026-08-27 | Visit | A-1059 | C-3141 |   | Staff reminder | Walked the office with Jodi Bledsoe. Desk-side bins are getting emptied into the trash. She will remind staff. |   | Luz Pierce |
| V-5690 | 2026-08-31 | Email | A-1078 | C-3171 |   | Sample documents | Sent Yolanda Womack our sample certificate and the bonding letter. |   | Luz Pierce |
| V-5694 | 2026-09-02 | Call | A-1033 | C-3029 |   | Service check | Gwen Stroud says all good. Lease is up this fall, may move. |   | Luz Pierce |
| V-5696 | 2026-09-02 | Visit | A-1023 | C-3087 |   | Billing check | Pam Abbott confirmed we still have the right billing address. |   | Luz Pierce |
| V-5698 | 2026-09-02 | Visit | A-1053 | C-3129 |   | Drop-in | Left brochure and card for Jared Teague. |   | Luz Pierce |
| V-5700 | 2026-09-03 | Visit | A-1030 | C-3099 |   | Staff reminder | Met Veronica Hinkle and showed new staff what can go in the console. No binders, no hanging-file rails. |   | Luz Pierce |
| V-5701 | 2026-09-03 | Visit | A-1077 | C-3170 |   | Service check | Asked about storage. They keep everything on site and plan to stay that way. |   | Luz Pierce |
| V-5702 | 2026-09-03 | Call | A-1056 | C-3136 |   | Lock repair follow-up | Called to confirm the swapped lock works. It does. |   | Luz Pierce |
| V-5703 | 2026-09-03 | Visit | A-1090 | C-3190 |   | Service check | Bin was only a third full. Randy Mapes wants to leave it as is through year end. |   | Luz Pierce |
| V-5705 | 2026-09-08 | Visit | A-1026 | C-3023 | O-2179 | Renewal due 11/30 | Reviewed service with Madison Campbell. No issues. Left renewal quote at \$67/stop, 3 years. She is taking it to their administrator. | 2026-10-19 | Luz Pierce |
| V-5707 | 2026-09-08 | Visit | A-1089 | C-3188 |   | Service check | Marisol Bynum wants a heads-up before any schedule change. Told Ruben. |   | Luz Pierce |
| V-5709 | 2026-09-08 | Visit | A-1069 | C-3158 |   | Service check | Stopped in. Vicki Quintana says service is fine, no changes. |   | Luz Pierce |
| V-5711 | 2026-09-09 | Visit | A-1038 | C-3031 |   | Service check | Denise Fallon would like the driver earlier in the day. Passed to Ruben. |   | Luz Pierce |
| V-5712 | 2026-09-09 | Visit | A-1024 | C-3092 |   | Staff reminder | Dropped off fresh 'what to shred' cards. |   | Luz Pierce |
| V-5714 | 2026-09-10 | Visit | A-1030 | C-3099 |   | Service check | Quarterly check-in. Two new hires, no extra paper yet. |   | Luz Pierce |
| V-5715 | 2026-09-15 | Visit | A-1083 | C-3054 | O-2184 | Quote, 1 console every 4 weeks | Walked Patty Wilcox through the quote at \$42/stop. She wants to check the budget. | 2026-10-12 | Luz Pierce |
| V-5717 | 2026-09-16 | Visit | A-1067 | C-3046 | O-2188 | Quote, 2 consoles every 4 weeks | Gave Jo Beth Carr the quote at \$58/stop. She is getting one other price. | 2026-10-12 | Luz Pierce |
| V-5718 | 2026-09-16 | Visit | A-1032 | C-3105 |   | Service check | Darren Kuhn may have old files to clear out after year end. Not ready to talk yet. |   | Luz Pierce |
| V-5720 | 2026-09-17 | Voicemail | A-1064 | C-3045 | O-2163 | Quote follow-up | Second message to Carla. Asked her to call or email either way. | 2026-10-13 | Luz Pierce |

… (30 more rows in the original file)

## CRM\_import\_template.xlsx

[Open the file](inputs/CRM_import_template.xlsx) · Excel workbook, 118 KB

**Sheet: Accounts**

| Action | Account ID | Account Name | AKA / Former Name | Parent Account ID | Type | Industry | Service Address | City | State | ZIP | Main Phone | Billing Email | PO Required | Frequency | Route Day |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

… (1,502 more rows and more columns in the original file)

**Sheet: Contacts**

| Action | Contact ID | Account ID | First Name | Last Name | Title | Role | Phone | Ext | Mobile | Email | Primary | Email Opt-Out | Status | Contact Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

… (722 more rows in the original file)

**Sheet: Opportunities**

| Action | Opp ID | Account ID | Opp Name | Opp Type | Stage | Amount | Close Date | Next Step | Next Step Date | Loss Reason | Competitor | Owner |
|---|---|---|---|---|---|---|---|---|---|---|---|---|

… (602 more rows in the original file)

**Sheet: Activities**

| Action | Activity ID | Date | Type | Account ID | Contact ID | Opp ID | Subject | Notes | Follow-Up Date | Owner |
|---|---|---|---|---|---|---|---|---|---|---|

… (482 more rows in the original file)

**Sheet: Picklists**

| Action | Account Type | Industry | Frequency | Route Day | Current Vendor | Yes / No | Contact Role | Contact Status | Opp Type | Stage | Loss Reason | Competitor | Activity Type |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| NEW | Prospect | Accounting | Weekly | Mon | None | Y | Decision Maker | Active | New Scheduled Service | Qualify | Price | Vaultline | Visit |
| UPDATE | Customer | Agriculture | Every 2 Weeks | Tue | In-House | N | Day-to-Day | Left | Add-On | Site Walk | No Need | Caprock Secure Destruction | Call |
|   | Former Customer | Banking | Every 4 Weeks | Wed | Vaultline |   | Billing/AP |   | Purge | Quoted | Under Contract | In-House | Voicemail |
|   | Duplicate | Dental | Every 8 Weeks | Thu | Caprock Secure Destruction |   | Gatekeeper |   | Storage | Verbal | No Decision | Other | Email |
|   |   | Education | On Call | Fri | Other |   |   |   | Renewal | Closed Won | Out of Business/Moved |   |   |
|   |   | Energy |   |   | Unknown |   |   |   |   | Closed Lost |   |   |   |
|   |   | Government |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Home Health &amp; Hospice |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Insurance |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Legal |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Medical |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Other Professional |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Property Management |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Retail / Other |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Staffing |   |   |   |   |   |   |   |   |   |   |   |
|   |   | Title &amp; Escrow |   |   |   |   |   |   |   |   |   |   |   |

## Dispatch\_change\_log\_2026-10-12\_to\_10-16.csv

[Open the file](inputs/Dispatch_change_log_2026-10-12_to_10-16.csv) · CSV table, 3 KB

| Entry | Entered | Time | By | Acct | Customer | City | Change | From | To | Effective | Comment |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 8841 | 10/12/2026 | 11:02 | RP | A-1018 | Sod House Title Co | Amarillo | CONTAINER | 2 consoles | 3 consoles | 10/14/2026 | per Luz. Rate 58.00 to 74.00. Console in break room |
| 8842 | 10/13/2026 | 09:48 | RP | A-1044 | Amistad Insurance Group | Amarillo | PURGE DONE | 50 box est | 58 boxes | 10/13/2026 | 6.50/box. Billed 377.00. COD 26-10447 |
| 8845 | 10/13/2026 | 13:15 | RP | A-1072 | Tri-County Juvenile Services | Canyon | CONTAINER | 1 64-gal | 1 96-gal | 10/13/2026 | 64 lid broken, no 64s in yard. Leaving the 96. No rate change |
| 8846 | 10/13/2026 | 15:52 | RP | A-1038 | Quail Run Urgent Care | Amarillo | MAKE-UP STOP | missed 10/08 | sched 10/14 | 10/14/2026 | per Luz. Truck 2 |
| 8847 | 10/14/2026 | 08:20 | RP | A-1038 | Quail Run Urgent Care | Amarillo | MAKE-UP STOP | sched 10/14 | completed | 10/14/2026 | 3 consoles. No charge. Regular stop Thu stays |
| 8848 | 10/14/2026 | 11:40 | RP | A-1052 | Yucca Family Medicine | Hereford | FREQUENCY | Weekly | Every 2 Weeks | 11/06/2026 | per Luz. Same containers, same rate |
| 8849 | 10/14/2026 | 13:05 | DM | A-1026 | Sandhill Hospice | Amarillo | RATE | 64.00 | 67.00 | 12/01/2026 | Renewal rec'd |
| 8850 | 10/15/2026 | 10:12 | RP | A-1005 | Palo Blanco State Bank - Western St | Amarillo | STOP SERVICE | 2 consoles | pull both | 11/19/2026 | per Luz. Branch closes 11/20. Final pickup 11/19 |
| 8851 | 10/15/2026 | 10:15 | RP | A-1004 | Palo Blanco State Bank - Georgia St | Amarillo | CONTAINER | 2 consoles | 3 consoles | 11/19/2026 | per Luz. Console coming from Western St. Rate 52.00 to 66.00 |
| 8853 | 10/15/2026 | 14:31 | RP | A-1028 | Lone Wolf Trucking &amp; Logistics | Amarillo | ACCESS | gate 2210# | gate 4471# | 10/15/2026 | New code from their dispatcher |
| 8854 | 10/15/2026 | 15:20 | RP | A-1022 | Window on the Plains Dental | Dumas | ROUTE DAY | Wed | Thu | 10/22/2026 | Dumas/Dalhart loop moves to Thu. Customers notified by phone |
| 8857 | 10/15/2026 | 15:20 | RP | A-1031 | Moore Plains Family Clinic | Dumas | ROUTE DAY | Wed | Thu | 10/22/2026 | Dumas/Dalhart loop moves to Thu. Customers notified by phone |
| 8860 | 10/15/2026 | 15:20 | RP | A-1032 | Rita Blanca Home Care | Dalhart | ROUTE DAY | Wed | Thu | 10/22/2026 | Dumas/Dalhart loop moves to Thu. Customers notified by phone |
| 8862 | 10/15/2026 | 15:20 | RP | A-1057 | XL Corner Insurance Agency | Dalhart | ROUTE DAY | Wed | Thu | 10/22/2026 | Dumas/Dalhart loop moves to Thu. Customers notified by phone |
| 8863 | 10/15/2026 | 15:20 | RP | A-1061 | Stratton Seed &amp; Grain | Dumas | ROUTE DAY | Wed | Thu | 10/22/2026 | Dumas/Dalhart loop moves to Thu. Customers notified by phone |
| 8865 | 10/16/2026 | 08:15 | RP | A-1070 | Sunset Bone &amp; Joint | Amarillo | NEW START |   | 3 consoles + 1 64-gal / Every 2 Weeks / Tue | 10/27/2026 | 92.00/stop. Deliver and lock in same trip. Rear entrance off parking lot |
| 8868 | 10/16/2026 | 08:40 | RP | A-1033 | Mirasol Home Health | Amarillo | ADDRESS | 1616 S Kentucky St Ste B-150 | 6900 Interstate 40 W Ste 220 | 11/04/2026 | First stop at new office. Same containers, same day |
| 8869 | 10/16/2026 | 09:05 | RP | A-1049 | Cross Bar Staffing | Amarillo | STOP SERVICE | 1 console | pull | 10/28/2026 | per Luz. Office closing. Final pickup 10/28 |

## Luz\_customer\_email\_wk\_2026-10-12.pdf

[Open the file](inputs/Luz_customer_email_wk_2026-10-12.pdf) · PDF, 52 KB

```
--- page 1 of 11 ---
Printed 10/16/2026 11:52 AM
1/11
Tierra Blanca Shredding & Records Mail
Luz Pierce <lpierce@tierrablancashred.com>
Haskett & Boyle is now Haskett Rowe & Co.
Elaine Foss <elaine@haskettrowe.com>
Mon, Oct 12, 2026, 4:05 PM
To: Luz Pierce <lpierce@tierrablancashred.com>
Good afternoon Luz,
Haskett & Boyle CPAs and Rowe Accounting have merged. Effective today we are Haskett Rowe & Co. Please
change the name on our account and on your invoices.
New e-mail addresses:
Neil Haskett: neil@haskettrowe.com
Elaine Foss: elaine@haskettrowe.com
Invoices: billing@haskettrowe.com
The haskettboyle.com addresses shut off October 31. Our street address and phone number stay the same.
Thank you,
Elaine Foss
Firm Administrator
Haskett Rowe & Co.
1501 4th Ave, Canyon, TX 79015 | 806-555-6604

--- page 2 of 11 ---
Printed 10/16/2026 11:52 AM
2/11
Tierra Blanca Shredding & Records Mail
Luz Pierce <lpierce@tierrablancashred.com>
Pickup schedule
Teresa Baca <tbaca@yuccafm.com>
Tue, Oct 13, 2026, 8:12 AM
To: Luz Pierce <lpierce@tierrablancashred.com>
Luz,
Our charts are all scanned as they come in now and the bins are not half full when your driver gets here. Can
we go to every other week? We'd keep the same bins.
Teresa Baca
Practice Administrator, Yucca Family Medicine
Luz Pierce <lpierce@tierrablancashred.com>
Tue, Oct 13, 2026, 8:40 AM
To: Teresa Baca <tbaca@yuccafm.com>
Morning Teresa, that's no problem. I'm in Hereford tomorrow, I'll come by around 11 and we'll set it up.
Luz

--- page 3 of 11 ---
Printed 10/16/2026 11:52 AM
3/11
Tierra Blanca Shredding & Records Mail
Luz Pierce <lpierce@tierrablancashred.com>
Service agreement - Rimrock PT Canyon
Luz Pierce <lpierce@tierrablancashred.com>
Tue, Oct 13, 2026, 11:20 AM
To: Abebe Jones <ajones@rimrockpt.com>
Abebe,
Good to meet you this morning. Attached is the agreement for the Canyon clinic, 2 consoles every 4 weeks at
$58.00 per stop. Sign page 3 and send it back to me. I'll call you Tuesday the 20th if I don't have it.
Luz Pierce
Tierra Blanca Shredding & Records | 806-555-0170
Attachment: Rimrock_PT_Canyon_agreement.pdf

--- page 4 of 11 ---
Printed 10/16/2026 11:52 AM
4/11
Tierra Blanca Shredding & Records Mail
Luz Pierce <lpierce@tierrablancashred.com>
Re: October news from Tierra Blanca Shredding
Paula Reyes <preyes@mesquitederm.com>
Tue, Oct 13, 2026, 1:47 PM
To: Luz Pierce <lpierce@tierrablancashred.com>
Please take me off the newsletter and any other mass e-mails. My inbox can't handle it. If you need me just call
the office. Service is fine.
Paula Reyes
Mesquite Dermatology

--- page 5 of 11 ---
Printed 10/16/2026 11:52 AM
5/11
Tierra Blanca Shredding & Records Mail
Luz Pierce <lpierce@tierrablancashred.com>
Signed renewal
Madison Campbell <mcampbell@sandhillhospice.org>
Wed, Oct 14, 2026, 11:26 AM
To: Luz Pierce <lpierce@tierrablancashred.com>
Hi Luz,
The signed renewal is attached. Three years, December 1, 2026 through November 30, 2029, at $67.00 per
stop, every two weeks, same containers.
Please keep listing both departments on the certificates. The surveyors look for it.
Madison Campbell
Director of Compliance
Sandhill Hospice | 806-555-5214
Attachment: Sandhill_renewal_signed_101426.pdf

--- page 6 of 11 ---
Printed 10/16/2026 11:52 AM
6/11
Tierra Blanca Shredding & Records Mail
Luz Pierce <lpierce@tierrablancashred.com>
Invoices for Stratton Seed & Grain
Joyce Pell <ap@strattonseed.com>
Wed, Oct 14, 2026, 2:03 PM
To: Luz Pierce <lpierce@tierrablancashred.com>
Hello,
I have taken over accounts payable from Ron Hatch, who retired last month. Please send invoices to
ap@strattonseed.com from now on, not to Ron's address.
We also now need a purchase order number on every invoice. Yours is 26-0388 and it is good through
9/30/2027.
You can reach me at the main number, ext. 3.
Joyce Pell
Accounts Payable
Stratton Seed & Grain, Dumas, TX

--- page 7 of 11 ---
Printed 10/16/2026 11:52 AM
7/11
Tierra Blanca Shredding & Records Mail
Luz Pierce <lpierce@tierrablancashred.com>
Revised purge quote
Luz Pierce <lpierce@tierrablancashred.com>
Thu, Oct 15, 2026, 7:38 AM
To: Rachel Ramos <rramos@citacanyonisd.org>
Rachel,
Revised quote attached: 165 boxes at $6.00, $990.00 total, picked up from the ag shop with a certificate of
destruction. We'll hold for your PO number. I'll call Wednesday to see how the board vote went.
Luz Pierce
Tierra Blanca Shredding & Records | 806-555-0170
Attachment: Cita_Canyon_ISD_purge_quote_rev1.pdf

--- page 8 of 11 ---
Printed 10/16/2026 11:52 AM
8/11
Tierra Blanca Shredding & Records Mail
Luz Pierce <lpierce@tierrablancashred.com>
We're moving
Gwen Stroud <gstroud@mirasolhh.com>
Thu, Oct 15, 2026, 8:05 AM
To: Luz Pierce <lpierce@tierrablancashred.com>
Luz,
Mirasol Home Health is moving the weekend of October 31. We open Monday, November 2 at:
6900 Interstate 40 W, Suite 220
Amarillo, TX 79106
Phone and e-mail stay the same. Please move our two consoles to the new suite for the November 4 pickup.
Same drill with the front desk and the door. Call me if you need anything.
Gwen Stroud
Administrator

--- page 9 of 11 ---
Printed 10/16/2026 11:52 AM
9/11
Tierra Blanca Shredding & Records Mail
Luz Pierce <lpierce@tierrablancashred.com>
Signed service agreement
Curtis Vogel <cvogel@sunsetbonejoint.com>
Thu, Oct 15, 2026, 4:52 PM
To: Luz Pierce <lpierce@tierrablancashred.com>
Luz,
Signed agreement attached, with the 64-gallon added. Term is October 27, 2026 through October 26, 2029.
Invoices go to ap@sunsetbonejoint.com. Shauna Reid runs our billing office and will be the one paying you. Her
direct line is 806-555-9655 and her e-mail is sreid@sunsetbonejoint.com. No PO needed.
Curtis Vogel
Practice Administrator
Sunset Bone & Joint
Attachment: Sunset_BJ_service_agreement_signed.pdf

--- page 10 of 11 ---
Printed 10/16/2026 11:52 AM
10/11
Tierra Blanca Shredding & Records Mail
Luz Pierce <lpierce@tierrablancashred.com>
Amarillo office closing
Vince Oakley <voakley@crossbarstaffing.com>
Thu, Oct 15, 2026, 5:31 PM
To: Luz Pierce <lpierce@tierrablancashred.com>
Luz,
We won't be renewing. Corporate is closing the Amarillo branch and our last day in the building is October 30.
The agreement is up on the 31st anyway so I think the timing works. Can you get the console out before then?
Thanks for everything, it's been a good service.
Vince Oakley
Cross Bar Staffing

--- page 11 of 11 ---
Printed 10/16/2026 11:52 AM
11/11
Tierra Blanca Shredding & Records Mail
Luz Pierce <lpierce@tierrablancashred.com>
New job
Dale Pruitt <dpruitt@dixoncreekpipeline.com>
Thu, Oct 15, 2026, 6:44 PM
To: Luz Pierce <lpierce@tierrablancashred.com>
Hey Luz,
I left Caliche Ridge two weeks ago and I'm office manager at Dixon Creek Pipeline now. I took over for Norm
Aldridge, he left in September. Nobody here has ever set up shredding. Give me a call, I'd like to get you in
here.
Office is 806-555-7540, I'm ext. 5. Same cell, 806-555-0917.
Dale
```

## Luz\_field\_notes\_wk\_2026-10-12.txt

[Open the file](inputs/Luz_field_notes_wk_2026-10-12.txt) · text, 5 KB

```
FIELD NOTES wk of 10/12  (Luz, off my phone)

MON 10/12
Bluestem Dental 9:15 - Tammy Rudd is gone, last day was 9/25. New ofc mgr is Kelsey Ortiz, got her card, she handles everything now. They have 40 bxs of old charts in the back closet past retention. Wants them gone before Thxgiving. Left her a written quote, $7/bx, $280. She has to run it by Dr Nunn, will know by Fri 10/23, I'm calling her that day. Reg svc is fine.

Palo Blanco downtown - locked. Columbus Day. Duh. Going Thurs.

Sod House Title 10:40 - Marcy Dunn. Both cnsls are packed by the 2nd wk every time, closings way up. Said yes to a 3rd on the spot, still every 2 wks. $58 to $74/stop. Texted Ruben. Main # is 806-555-4471 now, the old one is just the fax.

Llano Vista Peds 1:30 - called Jo Beth Carr. They signed w/ Vaultline. Price. V came in at $44/stop, we were at $58. 2 yr deal, runs thru 10/9/28. She was nice about it, said call before it's up. Put me down for 7/10/28.

Olsen Park Prop Mgmt 2:15 - called Greg Sillman. Everything is in the software now, they barely print. No need, take it off the list.

Dumas Hearing 3:00 - called Patty Wilcox. Still wants it but not this yr, new budget in Jan. Same price is good. Call her Mon 1/11, she figures they decide by Fri 1/15.

TUES 10/13  Canyon
Haskett 9:00 - dropped in on Neil. The merger went thru, name on the door is Haskett Rowe & Co. Got his new card. Same people, same spot, same svc. He's happy.

Rimrock PT 10:15 - they're opening a 2nd clinic in Canyon. 2210 4th Ave Ste B, 79015, ph 806-555-7730. Walked it w/ Abebe Jones, he'll be clinic mgr (card). 2 cnsls q4w, $58/stop. Separate agreement for this location, bills go to the same place as the Amarillo clinic. Abebe says yes and Dr Strand said yes on speaker while I was standing there. Abebe is getting it signed and back to me by Tues 10/20, I'll call him that day if I don't have it. They want to start wk of 11/9.

Cita Canyon ISD 1:15 - Rachel Ramos. Box count went up, it's 165 not 120. Same $6. Needs a revised quote in writing and nothing moves w/o a PO, ever. Board votes Tues 10/20, PO by Fri 10/23 if it passes. I'm calling her Wed 10/21.

Quail Run UC 3:30 - Denise Fallon called me. Truck missed them Thurs 10/8, cnsls are full, not happy. Ruben's sending a truck tomorrow a.m. Told her I'd call after.

Plemons Eye 4:10 - VM for Carla Stubbs, #3. Nothing back since Aug. One more call Fri 11/6 and if I get nothing I'm closing it that day.

WED 10/14  Hereford
Frio Draw 9:30 - Hector Murphy. Walked the office and the scale house. They burn it all in a barrel out back. Told him 2 64-gals q4w, it'll be $64/stop. I owe him the written quote by Wed 10/21. He can decide by Fri 10/30. BTW we have them in the CRM twice, same place. Go with the name and # on his card. Darla Voss retired.

Yucca Fam Med 11:00 - Teresa Baca, about her email. They scan everything now so half the paper. Going to every other wk. Same containers, same $. Ruben has it. No complaints otherwise.

Whiteface Title & Abstract 11:45 - cold stop. 128 W 3rd St, Hereford 79045, ph 806-555-2816. Talked to Sonia Leal at the front desk. Owner is Ray Garza, it's his call, he's only in Thurs mornings. Little strip shredder in the back room. Didn't get into what they need. Left card + brochure. Going back Thurs 10/22 a.m.

Quail Run 2:30 - called Denise from the truck. They came this morning, all 3 emptied. She's good.

pick up Mateo 4:30!!

THURS 10/15
Palo Blanco downtown 9:00 - Walt Embry retired Fri. New VP Ops is Priya Nair (card), she has all 4 locations now. Western St branch closes Fri 11/20. Last pickup there is 11/19, pull both cnsls. One goes to Georgia St so they'll have 3, $52 to $66/stop, still weekly. Priya OK'd it. Main and Canyon no change.

Briggs Ledbetter 10:30 - Nora Tidwell. She counted, 140 bxs of closed files she wants out of the hallway. Storage at .40/bx/mo. Left her the written quote. Partners decide at their mtg Mon 10/26. I call her Tues 10/27. Shredding no change.

Santa Fe Crossing CU 1:00 - walked all 3 floors w/ Lorena Tafoya (card). 3 cnsls + 1 96-gal, q2w, $98/stop. They're on Vaultline til 3/31/27 and it auto-renews unless they give 60 days notice. She wants the written quote by Fri 11/6, takes it to her board in Dec, answer by 12/18. Leaves time to give notice.

Sunset Bone & Joint 2:40 - called Curtis Vogel. Signing today. Adding 1 64-gal for the billing office so 3 cnsls + 1 64, $92/stop, every 2 wks. Starts Tues 10/27.

Mirasol 3:30 - called Gwen Stroud back about the move. New address is in her email. Nothing else changes. (Her husband is back in the hospital, poor thing. Keep calls short.)

FRI 10/16
Cross Bar Staffing 8:30 - called Vince Oakley about his email. Amarillo office is done at the end of the month, they're running it all from Lubbock. Nothing to save. Final pickup Wed 10/28. Mark the renewal lost today.

Dixon Creek Pipeline 9:00 - called Dale Pruitt back. 8 people in the office, payroll + land files, all going in the trash right now. Prob 1 cnsl q4w, $42. It's his decision. Going out to look Wed 10/21 at 10. He'd like it settled by Fri 11/13.

Caliche Ridge 9:40 - called to see who has shredding now that Dale's gone. Becca Lyle, admin asst, ext 14, blyle@calicheridge.com. It's hers now. Stays on call like before.

Sandhill 10:15 - called Madison Campbell, thanked her for the renewal. She's all set.

done. back Mon
```
