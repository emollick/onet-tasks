# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## build-notes.pdf

[Open the file](inputs/build-notes.pdf) · PDF, 9 KB

```
--- page 1 of 3 ---
Heating Help build notes
Page 1
Build notes: Heating Help section
Elijah Hernandez, Web. September 16, 2026. Goes at www.cumberlandknobs.org/heating/ and replaces the single page that is
there now.
Who it's for
Mostly people on a phone, often an older one with a weak signal, trying to work out whether they qualify, what to
bring and which day to show up. Our front desks use it too, reading it out to callers.
Pages
File
Page title
What's on it
heating/index.html
Heating Help
Banner, the two programs side by side, how it works, early
appointments
heating/qualify.html
Do You Qualify?
Income checker, limits table, who and what to count
heating/bring.html
What to Bring
Checklist that prints on one sheet, link to the No Income
Statement
heating/apply.html
When and Where to Apply
Day finder, last name table, nine offices, six outreach sites,
closed days
heating/questions.html
Common Questions
Brenda's ten questions
Same header and footer as the template on all five, plus a small section menu that links the five pages and shows
which one you're on. The PDF form goes in heating/files/. On the front page drop the last breadcrumb step, since
it would say Heating Help twice.
Banner
Front page only. Picks its message from today's date using the table at the end of Brenda's copy. Put
?date=2026-11-12 on the address to pretend it's that day, so Brenda can look at every message before we go
live. With scripts off it should say: "Heating Subsidy runs November 2 to December 11, 2026. Heating Crisis runs
January 11 to March 31, 2027."
Income checker
•
Household size and last month's income in, one of Brenda's two messages out, on the same page with no
reload.
•
At the limit counts as within it. Over 8 people, add the per-person amount from Tim's sheet.
•
People will type $2,400.50 or 2400 or leave it blank. Take the first two, and zero is a real answer. If it's blank or
not a number, say what to fix next to the box.
•
Nothing typed gets stored, put in the address or sent anywhere.
Day finder
•
County and first letter of last name in. Out comes the day, then that county's office with address, phone, time
zone and its hours on that day (Fridays are short at some offices). Under that, any outreach sites in the county
with their dates, or nothing if there aren't any.
•
Always include Brenda's "Missed your day?" line. If the day has already gone by, lead with that line instead of
the day.
•
After December 11, show the banner message for that date in place of a day. ?date= works here too.

--- page 2 of 3 ---
Heating Help build notes
Page 2
House rules
•
WCAG 2.1 AA. Works by keyboard, labels on everything, results get announced to a screen reader, no
meaning by color alone.
•
Has to work at 320 pixels wide with no sideways scrolling. Tables and listings included.
•
Plain HTML, CSS and JavaScript. No frameworks, no build step on the server, nothing loaded from another
site, no tracking. No photos this round.
•
The limits, last name days, offices, outreach dates and closed days are real HTML on the page, so they're
there with scripts off. The scripts can read those tables or one data file, whichever you like. Either way leave a
comment at the top saying what to change next year.
•
Don't edit site.css, the whole site uses it. Use its classes where they fit and put anything extra in
heating/heating.css.
•
Phone numbers are tel: links. Addresses link to a map search. Dates in text are written out like Monday,
November 2.
•
Every page gets its own title, following the template, and a description of 155 characters or less.
•
We support the last two years of Chrome, Edge, Safari and Firefox.

--- page 3 of 3 ---
Heating Help build notes
Page 3
Rough sketches
Phone width. Order and grouping matter, the exact look is up to you as long as it belongs with the rest of the site.
index.html
logo + site menu (template)
Home / Heating Help
Section menu: 5 links
current one marked
footer (template)
Heating Help
BANNER (by date)
See if you qualify
Find your day and place
There are two kinds of help
Heating Subsidy
dates
Heating Crisis
dates
(side by side on a wide screen)
How it works  1 2 3 4
60 or older, or a disability?
Questions?
qualify.html
logo + site menu (template)
Home / Heating Help / ...
Section menu: 5 links
current one marked
footer (template)
Do You Qualify?
How many people live in your home?
4
Total income last month, before taxes
$ 3,900
Check
Within the limit
Monthly income limits, 2026-27
People
Monthly limit
1
$ ...
2
$ ...
3
$ ...
...
$ ...
8
$ ...
each more
$ ...
Who to count
What income to count
apply.html
logo + site menu (template)
Home / Heating Help / ...
Section menu: 5 links
current one marked
footer (template)
When and Where to Apply
Your county
Choose...
v
First letter of your last name
Choose...
v
Find my day
Your day: weekday, date
Office, address, phone
Hours that day, time zone
Missed your day? ...
Outreach sites in this county
with dates
Last name days (table)
County offices (9)
County office name
address, phone, hours, note
County office name
address, phone, hours, note
Outreach sites (6)
Site, county
address, dates, hours, note
Days we are closed
```

## heating-copy-2026.docx

[Open the file](inputs/heating-copy-2026.docx) · Word document, 40 KB

From Brenda Garcia, Energy Assistance. September 15, 2026. Each page starts with a Page heading. Anything in \[brackets\] is a note to whoever builds it and does not go on the page.

#### Page 1. Heating Help

*\[This is the front page of the section. Banner goes right under the title, wording is at the end of this document.\]*

If you are having trouble paying to heat your home, we may be able to help. It does not matter what you heat with: electric, natural gas, propane, fuel oil, kerosene, coal or wood.

The Low Income Home Energy Assistance Program (LIHEAP) is open to renters and homeowners in our nine counties. It is free to apply, and you do not pay it back.

*\[Buttons: See if you qualify / Find your day and place\]*

##### There are two kinds of help

###### Heating Subsidy

Monday, November 2 to Friday, December 11, 2026

A one-time payment toward your heating costs. You do not have to be behind on your bill. During the first three weeks we take applications by the first letter of your last name, so the lines stay short.

###### Heating Crisis

Monday, January 11 to Wednesday, March 31, 2027, or until the money runs out

For households that are about to lose their heat. You can apply if one of these is true:

- You have a past-due or disconnect notice from your electric or gas company.

- You will run out of propane, fuel oil, kerosene, coal or wood in four days or less.

- Your heat is included in your rent and you have an eviction notice.

You can get both kinds of help in the same winter.

##### How it works

1.  Check the income limit for your household.

2.  Gather your papers.

3.  Come in on your day. A worker fills out the application with you. It takes about 30 minutes.

4.  We mail you a letter within 30 days. If you are approved, the payment goes straight to your utility company or fuel dealer.

##### 60 or older, or living with a disability?

If anyone in your household is 60 or older or has a disability, you can apply early. Early appointments run Monday, October 19 to Friday, October 30. Call your county office to book one starting Monday, October 5. If you cannot leave home, tell us when you call and we will work out a home visit.

##### Questions?

Call your county office, or email heating@cumberlandknobs.org.

#### Page 2. Do You Qualify?

You may qualify if you live in Adair, Boyle, Casey, Green, Lincoln, Marion, Russell, Taylor or Washington County, you pay for heat or it is included in your rent, and your household income is at or under the limit below.

*\[The checker goes here. Two boxes: How many people live in your home? / Total household income last month, before taxes\]*

*\[What the checker says when income is at or under the limit:\]*

It looks like you are within the income limit. The limit for a household of {number} is {amount} a month. The next step is to gather your papers and find your day.

*\[What it says when income is over:\]*

That is over the income limit. The limit for a household of {number} is {amount} a month. If your income just dropped, or you are not sure what to count, call your county office before you decide not to apply.

*\[Under the result either way:\]*

This is only a guide. Your county office makes the final decision from your papers. We do not save or send anything you type here.

##### Monthly income limits, 2026-27

*\[Table from Tim's workbook, Income limits tab. Just household size and the monthly amount, with the line for each person over 8.\]*

These limits are the same for Heating Subsidy and Heating Crisis.

##### Who to count

Count everyone who lives in your home and shares the heat, related or not. Count children and babies.

##### What income to count

Add up what everyone in the home received last month, before taxes and deductions. Last month means the whole calendar month before you apply. If you apply in November, use October.

Count:

- Wages and tips, before taxes

- Self-employment and farm income

- Social Security, SSI and disability

- Pensions, retirement and veterans benefits

- Unemployment and workers' compensation

- Child support and K-TAP

Do not count:

- SNAP (food stamps) or WIC

- Tax refunds

- Student loans and grants

- Money that a child under 18 earns

#### Page 3. What to Bring

*\[People print this one and stick it on the fridge. Please make sure it prints clean on one sheet, with boxes to check off.\]*

Bring these with you. If something is missing we have to ask you to come back, so please check the list before you leave home.

##### Everyone needs

- Photo ID for the person who is applying

- Proof of Social Security number for everyone in the home

- Proof of all income for everyone in the home for last month: pay stubs, award letters or a printout

- Your most recent heating bill, or a statement from your fuel dealer with your name and account number

##### Also bring, if it applies to you

- Heat is included in your rent: your lease, or a signed letter from your landlord that says so

- An adult in the home has no income: a No Income Statement, filled out and signed by that adult

- You pay for power ahead of time (prepay meter): a printout that shows your account number

- Someone is applying for you: a note you have signed and dated that gives their name

*\[Link No Income Statement to the PDF I am sending. Say it is a PDF, one page. We also have paper copies at every office, please say that too.\]*

##### For Heating Crisis, add one of these

- Your past-due or disconnect notice

- A statement that you have four days of fuel or less (we have the form at the office)

- Your eviction notice, if heat is included in your rent

#### Page 4. When and Where to Apply

Apply in the county where you live. You have to apply in person. There is no online application.

*\[The day finder goes here. Two boxes: Your county / First letter of your last name\]*

##### Last name days

From Monday, November 2 to Friday, November 20, county offices take applications by the first letter of your last name. Use the last name of the person who is applying.

*\[Table from Tim's Last name days tab.\]*

Missed your day? Come any open day from Monday, November 23 to Friday, December 11. Any last name is fine.

##### County offices

Adair, Green and Russell counties are on Central time. The rest are on Eastern time. Please arrive at least 45 minutes before closing so we have time to finish your application.

*\[The nine offices from Tim's workbook: address, phone, hours, and his note if there is one.\]*

##### Outreach sites

We also come to these places during Heating Subsidy. Any last name can apply at an outreach site in their county, on the dates shown. For questions, call the county office. Outreach sites do not take Heating Crisis applications.

*\[The six sites from Tim's workbook.\]*

##### Days we are closed

*\[From Tim's Closed days tab.\]*

#### Page 5. Common Questions

###### Do I have to be behind on my bill?

Not for Heating Subsidy. For Heating Crisis, you need a past-due or disconnect notice, four days of fuel or less, or an eviction notice if heat is included in your rent.

###### I got help last winter. Do I have to apply again?

Yes. You apply every year, with new papers.

###### Can I apply online or over the phone?

No. You have to apply in person, at your county office or at an outreach site in your county. If you cannot leave home, call your county office and ask about a home visit.

###### What if I miss my last name day?

Come any open day from Monday, November 23 to Friday, December 11, or go to an outreach site in your county on any of its dates.

###### Can someone else apply for me?

Yes. Send them with your papers and a signed, dated note that gives their name. They need to bring their own photo ID too.

###### My heat is included in my rent. Can I still apply?

Yes. Bring your lease or a signed letter from your landlord that says heat is included.

###### Will you give me the money?

No. The payment goes straight to your utility company or fuel dealer, and it shows up as a credit on your account.

###### Can I get Heating Subsidy and Heating Crisis?

Yes. They are separate, so you apply for each one.

###### My power is about to be shut off and Heating Crisis is not open yet. What should I do?

Call your utility company first and ask for a payment plan. Then call your county office. We may know of other help.

###### How will I find out if I was approved?

We mail you a letter within 30 days. Keep paying what you can on your bill while you wait.

#### Banner wording

*\[Front page, right under the title. Elijah says it can change by itself so nobody has to remember. Last day shown is included.\]*

| When                            | What it says                                                                                                                                                   |
|---------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Up to October 18, 2026          | Heating Subsidy opens Monday, November 2. If someone in your home is 60 or older or has a disability, call your county office to book an early appointment.    |
| October 19 to November 1        | Early appointments are going on now for households with someone 60 or older or someone with a disability. Everyone else can apply starting Monday, November 2. |
| November 2 to November 20       | Heating Subsidy is open. We are taking applications by last name. Find your day before you come.                                                               |
| November 21 to December 11      | Heating Subsidy is open to any last name through Friday, December 11.                                                                                          |
| December 12 to January 10, 2027 | Heating Subsidy is closed for this winter. Heating Crisis opens Monday, January 11.                                                                            |
| January 11 to March 31          | Heating Crisis is open through Wednesday, March 31, or until the money runs out. Call your county office before you come.                                      |
| April 1 on                      | Heating help is closed for the season. Please check back in the fall.                                                                                          |

## heating-sites-and-dates-2026.xlsx

[Open the file](inputs/heating-sites-and-dates-2026.xlsx) · Excel workbook, 11 KB

**Sheet: County offices**

| County offices, 2026-27 heating season |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Checked with each office by phone, week of Sept 8. Hours are local time for that office. TJ |   |   |   |   |   |   |   |   |   |   |   |   |
| ID | County | Office | Street | City | State | ZIP | Phone | Mon to Thu | Friday | Lunch | Time zone | Note for the web page |
| ADA | Adair | Adair County office | 402 Burkesville Street | Columbia | KY | 42728 | 270-555-0112 | 8:00 to 4:00 | 8:00 to 12:00 | Open through lunch | Central |   |
| BOY | Boyle | Boyle County office | 1260 Hustonville Road, Suite 4 | Danville | KY | 40422 | 859-555-0127 | 8:00 to 4:30 | 8:00 to 4:30 | Open through lunch | Eastern | Behind the credit union. Transit stops at the door. |
| CAS | Casey | Casey County office | 118 Middleburg Street | Liberty | KY | 42539 | 606-555-0141 | 8:00 to 4:30 | 8:00 to 4:30 | Open through lunch | Eastern | Ground floor of our main office. Use the Middleburg Street door. |
| GRE | Green | Green County office | 57 South Public Square | Greensburg | KY | 42743 | 270-555-0133 | 8:00 to 4:00 | 8:00 to 4:00 | Closed 12:00 to 1:00 | Central | Ramp is at the side door on Court Street. |
| LIN | Lincoln | Lincoln County office | 730 Danville Avenue | Stanford | KY | 40484 | 606-555-0158 | 8:00 to 4:00 | 8:00 to 4:00 | Open through lunch | Eastern | We moved here in July. We are no longer at 305 Depot Street. |
| MAR | Marion | Marion County office | 215 West Walnut Street | Lebanon | KY | 40033 | 270-555-0164 | 8:00 to 4:30 | 8:00 to 12:00 | Open through lunch | Eastern |   |
| RUS | Russell | Russell County office | 96 Monument Square | Jamestown | KY | 42629 | 270-555-0175 | 8:00 to 4:00 | 8:00 to 4:00 | Closed 12:00 to 12:30 | Central |   |
| TAY | Taylor | Taylor County office | 1511 East Broadway | Campbellsville | KY | 42718 | 270-555-0186 | 8:00 to 4:30 | 8:00 to 4:30 | Open through lunch | Eastern | Shares a lot with the Head Start center. Please park on the street side. |
| WAS | Washington | Washington County office | 140 Cross Main Street | Springfield | KY | 40069 | 859-555-0119 | 8:00 to 4:00 | 8:00 to 12:00 | Closed 12:00 to 1:00 (Mon to Thu) | Eastern |   |

**Sheet: Outreach sites**

| Outreach sites, Heating Subsidy only (Nov 2 to Dec 11) |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per visit. Any last name on any of these dates. Phone is the county office, nobody answers at the site. TJ |   |   |   |   |   |   |   |   |   |   |   |
| ID | County | Site | Street | City | State | ZIP | Phone | Date | Hours | Time zone | Note for the web page |
| ADA-2 | Adair | Knifley Community Center | 6120 Knifley Road | Knifley | KY | 42753 | 270-555-0112 | 2026-11-05 | 9:00 to 2:00 | Central |   |
| ADA-2 | Adair | Knifley Community Center | 6120 Knifley Road | Knifley | KY | 42753 | 270-555-0112 | 2026-11-19 | 9:00 to 2:00 | Central |   |
| ADA-2 | Adair | Knifley Community Center | 6120 Knifley Road | Knifley | KY | 42753 | 270-555-0112 | 2026-12-03 | 9:00 to 2:00 | Central |   |
| CAS-2 | Casey | Dunnville Fire Department | 95 Fire House Lane | Dunnville | KY | 42528 | 606-555-0141 | 2026-11-10 | 9:00 to 2:00 | Eastern | Park along the fence. Keep the bay doors clear. |
| CAS-2 | Casey | Dunnville Fire Department | 95 Fire House Lane | Dunnville | KY | 42528 | 606-555-0141 | 2026-11-24 | 9:00 to 2:00 | Eastern | Park along the fence. Keep the bay doors clear. |
| CAS-2 | Casey | Dunnville Fire Department | 95 Fire House Lane | Dunnville | KY | 42528 | 606-555-0141 | 2026-12-08 | 9:00 to 2:00 | Eastern | Park along the fence. Keep the bay doors clear. |
| LIN-2 | Lincoln | Hustonville City Hall | 44 Main Street | Hustonville | KY | 40437 | 606-555-0158 | 2026-11-12 | 10:00 to 3:00 | Eastern |   |
| LIN-2 | Lincoln | Hustonville City Hall | 44 Main Street | Hustonville | KY | 40437 | 606-555-0158 | 2026-12-10 | 10:00 to 3:00 | Eastern |   |
| MAR-2 | Marion | Loretto City Hall | 8810 Loretto Road | Loretto | KY | 40037 | 270-555-0164 | 2026-11-09 | 9:00 to 1:00 | Eastern |   |
| MAR-2 | Marion | Loretto City Hall | 8810 Loretto Road | Loretto | KY | 40037 | 270-555-0164 | 2026-11-23 | 9:00 to 1:00 | Eastern |   |
| MAR-2 | Marion | Loretto City Hall | 8810 Loretto Road | Loretto | KY | 40037 | 270-555-0164 | 2026-12-07 | 9:00 to 1:00 | Eastern |   |
| RUS-2 | Russell | Russell Springs Senior Center | 233 High Street | Russell Springs | KY | 42642 | 270-555-0175 | 2026-11-04 | 9:00 to 2:00 | Central | Lunch is served at 11:30, so come early or after 12:30 if you can. |
| RUS-2 | Russell | Russell Springs Senior Center | 233 High Street | Russell Springs | KY | 42642 | 270-555-0175 | 2026-11-18 | 9:00 to 2:00 | Central | Lunch is served at 11:30, so come early or after 12:30 if you can. |
| RUS-2 | Russell | Russell Springs Senior Center | 233 High Street | Russell Springs | KY | 42642 | 270-555-0175 | 2026-12-02 | 9:00 to 2:00 | Central | Lunch is served at 11:30, so come early or after 12:30 if you can. |
| RUS-2 | Russell | Russell Springs Senior Center | 233 High Street | Russell Springs | KY | 42642 | 270-555-0175 | 2026-12-09 | 9:00 to 2:00 | Central | Lunch is served at 11:30, so come early or after 12:30 if you can. |
| TAY-2 | Taylor | Mannsville Baptist Church, fellowship hall | 2075 Mannsville Road | Mannsville | KY | 42758 | 270-555-0186 | 2026-11-17 | 9:00 to 2:00 | Eastern | Door is on the back side, past the cemetery. |
| TAY-2 | Taylor | Mannsville Baptist Church, fellowship hall | 2075 Mannsville Road | Mannsville | KY | 42758 | 270-555-0186 | 2026-12-01 | 9:00 to 2:00 | Eastern | Door is on the back side, past the cemetery. |

**Sheet: Last name days**

| Last name days, all nine county offices |   |
|---|---|
| Same days in every county. From Nov 23 to Dec 11 any last name can come any open day. |   |
| Date | Last name starts with |
| 2026-11-02 | A, B |
| 2026-11-04 | C |
| 2026-11-05 | D, E |
| 2026-11-06 | F, G |
| 2026-11-09 | H |
| 2026-11-10 | I, J, K |
| 2026-11-12 | L |
| 2026-11-13 | M |
| 2026-11-16 | N, O, P |
| 2026-11-17 | Q, R |
| 2026-11-18 | S |
| 2026-11-19 | T, U, V |
| 2026-11-20 | W, X, Y, Z |

**Sheet: Closed days**

| Days every office is closed, Nov 2026 to Mar 2027 |   |   |
|---|---|---|
| First day | Last day | Reason |
| 2026-11-03 |   | Election Day |
| 2026-11-11 |   | Veterans Day |
| 2026-11-26 | 2026-11-27 | Thanksgiving |
| 2026-12-24 | 2027-01-01 | Christmas and New Year's |
| 2027-01-18 |   | Martin Luther King Jr. Day |
| 2027-03-26 |   | Good Friday |

**Sheet: Income limits**

| Income limits, 2026-27 |   |   |   |
|---|---|---|---|
| 150% of the 2026 federal poverty guidelines. Use the monthly column on the web. Same limits for Subsidy and Crisis. |   |   |   |
| People in household | 2026 poverty guideline, year | 150%, year | 150%, month (gross) |
| 1 | 15960 | 23940 | 1995 |
| 2 | 21640 | 32460 | 2705 |
| 3 | 27320 | 40980 | 3415 |
| 4 | 33000 | 49500 | 4125 |
| 5 | 38680 | 58020 | 4835 |
| 6 | 44360 | 66540 | 5545 |
| 7 | 50040 | 75060 | 6255 |
| 8 | 55720 | 83580 | 6965 |
| Each person over 8, add | 5680 | 8520 | 710 |

## logo.svg

[Open the file](inputs/logo.svg) · drawing (SVG), 1 KB

```
Cumberland Knobs Community Action Partnership 

   Cumberland Knobs 
   Community Action Partnership
```

## no-income-statement.pdf

[Open the file](inputs/no-income-statement.pdf) · PDF, 3 KB

```
Cumberland Knobs Community Action Partnership
Form EA-14, rev. 08/2026
No Income Statement
Each adult (18 or older) in the home who had no income last month fills out and signs one of these. Bring
it with the rest of your papers when you apply for Heating Subsidy or Heating Crisis.
Name of adult with no income
Address
City
County
Name of person applying
I had no income of any kind during the month of ______________________, 20____.
During that month my food, housing and other needs were paid for by (check all that apply):
Another person in my home
Family or friends outside my home
Savings
Other (explain): ______________________________________________
I understand that the agency may check this statement, and that giving false information may mean my
household has to pay back any help it received.
Signature
Date
Office use
Worker
Office
```

## page-template.html

[Open the file](inputs/page-template.html) · web page, 3 KB

```
{{PAGE TITLE}} | {{SECTION}} | Cumberland Knobs Community Action 

   Skip to main content 

            Programs 

            Head Start 

            Rides 

            Heating Help 

            Jobs 

            About Us 

          Home 

          {{SECTION}} 

         {{PAGE TITLE}}

       {{PAGE TITLE}}

      {{CONTENT}}

          Cumberland Knobs Community Action Partnership 

        118 Middleburg Street, Liberty, KY 42539

         606-555-0140 

         Serving Adair, Boyle, Casey, Green, Lincoln, Marion, Russell, Taylor and Washington counties.

         We are an equal opportunity provider and employer.

            Contact us 

            Board and meetings 

            Annual reports 

            Privacy 

            Accessibility 

            Nondiscrimination notice
```

## site.css

[Open the file](inputs/site.css) · style sheet, 5 KB

```
/* ------------------------------------------------------------------
   site.css  -  Cumberland Knobs Community Action Partnership
   Shared by every page on www.cumberlandknobs.org
   Last change 2026-06-30 EH: footer columns, focus outline
   ------------------------------------------------------------------ */

:root {
  --green: #1f5a46;
  --green-dark: #143d2f;
  --green-pale: #e8f0ec;
  --gold: #d9972b;        /* rules and borders only, too light for text */
  --gold-pale: #fdf4e1;
  --ink: #22302a;
  --ink-soft: #4b5a53;
  --line: #c9d3ce;
  --paper: #ffffff;
  --link: #17594a;
  --wrap: 66rem;
}

*, *::before, *::after { box-sizing: border-box; }

html { font-size: 106.25%; -webkit-text-size-adjust: 100%; }

body {
  margin: 0;
  background: var(--paper);
  color: var(--ink);
  font-family: Verdana, "DejaVu Sans", Geneva, sans-serif;
  font-size: 1rem;
  line-height: 1.6;
}

h1, h2, h3 {
  font-family: Georgia, "Times New Roman", serif;
  color: var(--green-dark);
  line-height: 1.25;
  margin: 1.6em 0 .5em;
}
h1 { font-size: 2rem; margin-top: .6em; }
h2 { font-size: 1.45rem; }
h3 { font-size: 1.15rem; }

p, ul, ol, dl, table { margin: 0 0 1em; }
li { margin-bottom: .35em; }

a { color: var(--link); }
a:hover { text-decoration-thickness: 2px; }
:focus-visible { outline: 3px solid var(--gold); outline-offset: 2px; box-shadow: 0 0 0 2px var(--green-dark); }

img { max-width: 100%; height: auto; }

.wrap { max-width: var(--wrap); margin: 0 auto; padding: 0 1rem; }

.skip {
  position: absolute; left: -999em;
  background: var(--green-dark); color: #fff; padding: .6em 1em;
}
.skip:focus { left: .5rem; top: .5rem; z-index: 10; }

.visually-hidden {
  position: absolute; width: 1px; height: 1px; margin: -1px; padding: 0;
  overflow: hidden; clip: rect(0 0 0 0); white-space: nowrap; border: 0;
}

/* ---------- header ---------- */
.site-header { border-bottom: 4px solid var(--gold); }
.site-header .wrap {
  display: flex; flex-wrap: wrap; align-items: center;
  justify-content: space-between; gap: .75rem 2rem;
  padding-top: .9rem; padding-bottom: .9rem;
}
.site-logo img { display: block; width: 16rem; }

.site-nav ul { list-style: none; display: flex; flex-wrap: wrap; gap: .25rem 1.25rem; margin: 0; padding: 0; }
.site-nav li { margin: 0; }
.site-nav a {
  display: inline-block; padding: .4rem 0; text-decoration: none;
  color: var(--green-dark); border-bottom: 3px solid transparent;
}
.site-nav a:hover { border-bottom-color: var(--green); }
.site-nav a[aria-current] { border-bottom-color: var(--gold); font-weight: 700; }

/* ---------- breadcrumb ---------- */
.breadcrumb { font-size: .85rem; padding-top: .9rem; }
.breadcrumb ol { list-style: none; margin: 0; padding: 0; display: flex; flex-wrap: wrap; }
.breadcrumb li { margin: 0; }
.breadcrumb li + li::before { content: "/"; padding: 0 .5em; color: var(--ink-soft); }

/* ---------- content bits ---------- */
main { padding-bottom: 3rem; }
main > .wrap > p, main > .wrap > ul, main > .wrap > ol { max-width: 44rem; }

.lede { font-size: 1.15rem; }

.btn {
  display: inline-block; padding: .7em 1.2em;
  background: var(--green); color: #fff; font: inherit; font-weight: 700;
  text-decoration: none; border: 2px solid var(--green); border-radius: 4px; cursor: pointer;
}
.btn:hover { background: var(--green-dark); border-color: var(--green-dark); }
.btn-plain { background: #fff; color: var(--green-dark); }
.btn-plain:hover { background: var(--green-pale); color: var(--green-dark); }

.notice {
  background: var(--gold-pale); border-left: 6px solid var(--gold);
  padding: 1rem 1.2rem; margin: 1.25rem 0;
}
.notice > :last-child { margin-bottom: 0; }

.card { border: 1px solid var(--line); border-top: 4px solid var(--green); padding: 1.1rem 1.2rem; background: #fff; }
.card > :first-child { margin-top: 0; }
.card > :last-child { margin-bottom: 0; }

.grid { display: grid; grid-template-columns: 1fr; gap: 1.25rem; margin: 1.25rem 0; }
@media (min-width: 42rem) { .grid { grid-template-columns: 1fr 1fr; } }

table { border-collapse: collapse; width: 100%; }
caption { text-align: left; font-weight: 700; padding-bottom: .5em; }
th, td { text-align: left; vertical-align: top; padding: .55em .7em; border-bottom: 1px solid var(--line); }
thead th { background: var(--green-pale); border-bottom: 2px solid var(--green); }

/* ---------- forms ---------- */
label, legend { font-weight: 700; }
input, select, textarea {
  font: inherit; color: inherit; background: #fff;
  border: 1px solid #66756e; border-radius: 3px; padding: .55em .6em; max-width: 100%;
}

/* ---------- footer ---------- */
.site-footer { background: var(--green-dark); color: #fff; font-size: .88rem; }
.site-footer .wrap { display: grid; gap: 1.5rem; padding-top: 2rem; padding-bottom: 2rem; }
@media (min-width: 42rem) { .site-footer .wrap { grid-template-columns: 2fr 1fr 1fr; } }
.site-footer a { color: #fff; }
.site-footer p { margin-bottom: .6em; }
.site-footer ul { list-style: none; margin: 0; padding: 0; }

@media print {
  .site-header, .site-nav, .breadcrumb, .site-footer, .skip { display: none; }
  body { font-size: 11pt; }
}
```
