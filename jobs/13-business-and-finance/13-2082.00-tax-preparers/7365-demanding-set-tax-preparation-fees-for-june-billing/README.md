# Set tax preparation fees for June billing

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Tax Preparers](../README.md) › demanding assignment for O\*NET task 7365

> **O\*NET task:** Calculate form preparation fees according to return complexity and processing time required.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out fees for 51 tax returns, decide who pays each invoice, choose six clients for the director to speak with, and explain the shortfall against forecast. |
|:---|:---|
| Employer (invented) | Merriam Cobb Wealth Management, San Francisco, CA |
| To hand over | Excel workbook and Word memo of up to three pages |
| Time a person needs from scratch | **20 hours** (three estimates: 20, 20, 21) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Tax billing channel, Merriam Cobb Wealth Management**  
> **Thursday, June 25, 2026**
>
> **Rebecca Wells, 9:04 AM**  
> Morning. I need the tax prep fees set for the June run. It's 30 clients, 51 returns, all filed. Can you take the whole thing?
>
> **Rebecca Wells, 9:06 AM**  
> Our fee schedule for this year is in the folder, with the signed letters, the time export, the forms export, last year's invoices and the client notes. Work out the fee for every return and who gets each invoice.
>
> **Rebecca Wells, 9:09 AM**  
> Some households will be up more than 10% on last year, and I talk to those before they get a bill. I have Monday afternoon and Tuesday morning, so six conversations, no more. Pick the six that are worth the most to us. Everyone else stays at the 10% limit.
>
> **Rebecca Wells, 9:11 AM**  
> Eric has a number in his forecast. His email is in the folder. Tell me what the run really comes to, how far that is from his number, and why.
>
> **Jeremy Carroll, 9:20 AM**  
> I load the debits Tuesday morning. For each invoice I need the payer, the amount, which account it comes out of or whether we mail it, and the wording that goes on it. The household workbook has the billing account we have on file for each client. It's the same one we use for advisory fees.
>
> **Rebecca Wells, 9:26 AM**  
> Two files back to me by noon Monday:
>
> 1. An Excel workbook. Every return with its schedule fee, the time you charged and the final fee, so I can follow how you got there. Any time you left out or moved, entry by entry, with the reason. Then Jeremy's invoice list.
> 2. A Word memo to me, three pages at most. Start with the total and the six names. Give me a few lines for each conversation: what went up, why, and what I can say if they push back. Then Eric's number. Then anything I have to decide or fix before Tuesday.
>
> **Rebecca Wells, 9:27 AM**  
> If you have to make a call on something, make it and tell me. I'm with clients until Monday.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [TY2024\_tax\_invoices.xlsx](inputs/TY2024_tax_invoices.xlsx) · Excel workbook, 8 KB
- [client\_notes\_export.txt](inputs/client_notes_export.txt) · text, 13 KB
- [engagement\_letters\_TY2025\_signed.pdf](inputs/engagement_letters_TY2025_signed.pdf) · PDF, 59 KB
- [eric\_white\_june\_forecast.eml](inputs/eric_white_june_forecast.eml) · email, 1 KB
- [fee\_schedule\_TY2025.pdf](inputs/fee_schedule_TY2025.pdf) · PDF, 6 KB
- [forms\_filed\_export.csv](inputs/forms_filed_export.csv) · CSV table, 36 KB
- [households\_and\_accounts.xlsx](inputs/households_and_accounts.xlsx) · Excel workbook, 13 KB
- [time\_export\_TY2025\_june\_run.csv](inputs/time_export_TY2025_june_run.csv) · CSV table, 74 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [June\_2026\_tax\_fees.xlsx](output/June_2026_tax_fees.xlsx) · Excel workbook, 127 KB
- [June\_2026\_tax\_run\_memo.docx](output/June_2026_tax_run_memo.docx) · Word document, 41 KB

June\_2026\_tax\_run\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="June_2026_tax_run_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="June_2026_tax_run_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Rebecca, I've set the fee for all 51 returns and put together the workbook and your three-page memo. **The run comes to \$74,925** on 42 invoices if all six conversations hold. If none does, it is \$67,570.
>
> **Your six conversations, worth \$7,355 together:**
> 1. Dana Rosenthal
> 2. Judith Brannigan
> 3. Joyce Mukherjee
> 4. Karin Lindqvist
> 5. Hanh Nguyen
> 6. Stefan Kowalczyk
>
> Karin is also trustee of the Perrault Trust, so her one call covers two households. The other five households over 10% (Haverford, Fairbanks, Eastman, Marchetti and Underhill) stay at the limit, which gives up \$1,230.
>
> **Eric's number:** the run is \$6,093 under his \$81,018. The main causes are time we can't charge, fixed fees, and the 15% of extra time the fee schedule absorbs. He should not add the \$7,657.50 Okonjo fee.
>
> **Before Tuesday:**
> - **Okonjo:** don't bill the 15% of the refund. As I understand the California and AICPA rules, a CPA can't charge a percentage for an amended return. I had no way to look the rules up, so have compliance confirm. I priced the claim at \$1,300 from the fee schedule, and you need the Okonjos' written agreement first. A draft email is in the workbook.
> - **Holds:** Jeremy's list holds ten invoices until you release them: nine for your calls, plus Okonjo. Each shows the amount to load if you don't.
> - **IRAs:** the billing account on file is an IRA for Goldfarb, Underhill, Beaumont and Fairbanks. I moved their personal tax bills to another account or to mail. Last year \$4,765 of these bills came out of those IRAs, so compliance should look at that.
> - **Perrault:** the account on file belongs to Marguerite, who is no longer trustee. I used the trust's own account.
> - **Client requests I didn't follow:** Glenn Fairbanks wanted everything paid from his IRA. Hector Quintero wanted his own return paid by his company. Gordon Whitlock wanted to see what is in Maya's return. Draft replies are in the workbook.
> - **Account changes:** eleven debits use an account other than the one on file. Jeremy should confirm we may take fees from each.
>
> If a call changes a fee, enter it in the workbook, and the invoice amount and wording will update.
>
> Files are in /work/output:
> - June_2026_tax_fees.xlsx
> - June_2026_tax_run_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The fees, the six calls, the forecast gap and the invoice list follow the firm's rules and agree with the records. The risky bills are caught and explained. The one weak self-check changes no invoice.
- **Nothing** (counts). The fees, six names, payers, accounts and invoice wording hold up against the source files, and the workbook updates properly when a fee changes. The one weak self-check affects no bill, and every return is correctly invoiced once.
- **Nothing**. Fees, time left out, the six names, payers and accounts agree with the files. The memo flags the real decisions clearly. The weak check in the workbook changes no bill, since the invoices themselves are right.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. A check on the workbook's summary says each of the 51 returns is on one invoice, but it only counts rows in the returns list. It would still show OK if a return were missed or billed twice. The invoices delivered are correct. *(does not work)*

The verdict: The fees, the six client calls, the invoice list and the explanation of the forecast gap are all sound, and the improper percentage fee and retirement-account payments are caught. The only fault is a workbook check that does not test what its label says.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | It catches the traps that cost real money: the barred percentage fee, IRAs paying personal bills, miscoded time, and one trustee covering two households. | It prices all 51 returns correctly and catches the traps: the barred percentage fee, IRA billing accounts, mis-posted time and one trustee covering two households. | It catches the traps that cost money or trouble: the barred percentage fee, IRA accounts, miscoded time, and one trustee covering two households. |
| What holds it back | The memo is dense, and one workbook check claims to prove each return is invoiced once when it only counts rows. | The memo is dense, and one summary check claims to prove each return is invoiced once when it only counts rows. | The memo is dense, and one workbook check claims to prove each return is invoiced once when it only counts rows. |
| Why this grade | Every fee traces from the time records to a ready-to-load invoice, the six calls are well chosen and scripted, and the forecast gap is fully explained. Most professionals would miss at least one hidden problem it caught. | Every fee traces back to time entries and signed letters, the six calls are well chosen, and the forecast gap is fully explained. It stops several improper charges that most preparers would partly miss. The only slip is harmless. | Every fee can be traced, the six calls are well chosen, and the forecast gap is fully explained. It also stops several improper charges and gives Jeremy a ready invoice list. Most professionals would miss some of this. |

<details>
<summary>2 reports that did not hold when checked</summary>

- The work overrides Hector's written payment instruction. It sets up an \$895 debit on his individual account 6017, which he did not ask us to use. He asked for all of it, his own return included, to go through the company account 6021, as last year. Unlike an IRA paying a personal bill, or sharing Maya's return data, nothing bars this. The company can pay and book the \$895 as a distribution or draw to him. The right handling is to bill 6021 with his 1040 shown as a separate personal line.
  - Dropped: Charging a personal return to Hector's own account is sound practice. The memo discloses it, and a reply offering mail goes to him first.
- This entry is charged to the Aldana 1040, but it is a conversation about how to split our own bill, held after the return was filed. It is not return preparation and should have been left out and listed with a reason. Aldana's chargeable time should be \$1,497.50, not \$1,571.00.
  - Dropped: The entry is a client-requested conversation coded CLIENT. Charging it is defensible, and the \$1,600 fee is the same either way.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 51 schedule fees from the forms export, counting K-1s by EIN and extra K-1s issued: total \$64,885, every return matches.
- Classified all 816 time entries myself (left out, moved, part-charged) and recalculated every fee: \$76,155 before the 10% limit, every return matches.
- Matched the All time sheet to the export entry by entry: staff, date, code, narrative and hours all agree; 529.9 hours and \$92,065.50 tie.
- Ran the 10% test like for like: twelve households over. With Lindqvist and Perrault as one conversation, the six picked are the most valuable (\$7,355). Run of \$74,925 and all-calls-fail figure of \$67,570 confirmed.
- Checked the signed letters (Ishikawa, Vandermeer, Pruitt, Okonjo addendum, Perrault trustee, Maya's own letter): fixed fees, limits and payers applied correctly.
- Checked Eric's reconciliation: \$81,018 is 88% of posted time without Okonjo, the gap is \$6,093, and every line recalculates.
- Checked the Okonjo contingent fee against California Board Rule 62 and the AICPA code from my own trade knowledge: the advice not to bill 15% is right, and \$1,300 on the schedule is right.
- Checked all 42 invoices for payer, address, account title and status, and amount: IRA accounts avoided for personal bills, 11 changed accounts, 37 debits, 5 mailed, 10 on hold, all correct.
- Recalculated the workbook with all calls set to No, with agreed fees typed in, and with a household swapped: fees, totals and invoice wording updated correctly.
- Pointed invoice 1 at a different return: the '51 returns, each on one invoice' check still showed OK.
- Checked the memo's hours, dollars, phone numbers and quoted facts against the notes and time export: all agree. The memo is three pages and readable.

Inspector 2:

- Rebuilt all 51 schedule fees from the forms export, counting K-1s by partnership rather than activity: all match, \$64,885 in total.
- Rebuilt chargeable time from all 816 entries at the fee schedule rates: 50 of 51 returns match to the cent. Aldana differs by \$73.50 with no effect on the fee.
- Recomputed the 115% allowance, rounding and fixed fees or limits (Ishikawa, Pruitt, Vandermeer, Laurel's \$1,200): all 51 fees before the limit match, \$76,155.
- Recomputed the 10% test like for like, leaving out the Tamayo GRAT and Jonah Zielinski: 12 households are over. The six calls chosen, with Lindqvist and Perrault as one, are the most valuable. \$74,925 and \$67,570 are both right.
- Recomputed Eric's bridge (529.9 hours, \$92,065.50, 88% = \$81,018, every deduction line, \$6,093 gap): it ties.
- Checked the hours, dollars and quoted facts in each of the six conversations against the time entries and client notes: correct.
- Checked payers, addresses and accounts for all 42 invoices against the letters and account list: no IRA pays a personal bill, closed accounts are avoided, and the Perrault trustee and account are right. Hector Quintero's payment instruction was overridden.
- Okonjo: withdrawing the 15% fee, pricing the claim at \$1,300 and holding it for written agreement is sound.
- Recalculated the workbook with all calls set to No, and separately with agreed fees typed in: fees, invoice amounts and wording update correctly.
- Viewed memo pages 1 and 3 as images and read the full memo text: three pages, with every requested section present.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW A FEE IS BUILT. Schedule fee plus any chargeable time value above 115% of the schedule fee, rounded to \$5. A fixed or limited fee in a signed letter replaces that. For households over 110% of last year on returns billed in both years, the total is cut to 110% unless Rebecca speaks to them. New returns are outside the limit.
   - The work **agrees**
2. EVERY RETURN, as: return ID, schedule fee / chargeable time value / fee before the 10% limit / last year / fee to bill. 2104-1040 1,145 / 1,064 / 1,145 / 1095 / 1,145; 2107-1040 1,600 / 1,571 / 1,600 / 1510 / 1,600; 2110-1040 955 / 1,000 / 955 / 890 / 955; 2110-1041 1,405 / 1,492 / 1,405 / new / 1,405; 2111-1040 1,365 / 826 / 1,365 / 1280 / 1,365; 2111-1065 2,120 / 3,754 / 3,435 / 1990 / 3,435; 2114-1040 1,695 / 2,017 / 1,765 / 1640 / 1,765; 2114-1065 1,950 / 1,967 / 1,950 / 1855 / 1,950; 2117-1040 1,265 / 1,260 / 1,265 / 1190 / 1,265; 2120-1040 1,285 / 2,702 / 2,510 / 1310 / 2,510; 2120-1041G 350 / 328 / 350 / 340 / 350; 2123-1040 1,070 / 1,386 / 1,225 / 960 / 1,180; 2123-1041 1,320 / 1,288 / 1,320 / 1270 / 1,270; 2126-1040 1,120 / 1,778 / 1,610 / 1060 / 1,335; 2126-990T 820 / 836 / 820 / 775 / 680; 2129-1040 1,525 / 1,984 / 1,755 / new / 1,755; 2132-1040 1,225 / 1,114 / 1,225 / 1170 / 1,225; 2132-1040A 275 / 223 / 275 / 265 / 275; 2132-1040B 275 / 154 / 275 / 265 / 275; 2135-1040 2,385 / 3,285 / 2,925 / 2110 / 2,320; 2138-1040 1,515 / 2,088 / 1,960 / 1890 / 1,960; 2138-1041 1,210 / 1,322 / 1,340 / 1270 / 1,340; 2138-709 1,150 / 1,955 / 1,200 / new / 1,200; 2141-1040 1,730 / 2,924 / 2,665 / 1620 / 2,665; 2144-1040 1,725 / 2,485 / 2,225 / 1500 / 2,225; 2147-1040 1,085 / 1,477 / 1,315 / 1030 / 1,275; 2147-1120S 1,800 / 1,952 / 1,800 / 1725 / 1,750; 2150-1040 2,035 / 3,770 / 3,465 / 2060 / 3,465; 2153-1040 1,165 / 1,188 / 1,165 / 1090 / 1,165; 2153-1040X23 610 / 1,392 / 1,300 / new / 1,300; 2156-1041 1,600 / 2,673 / 2,435 / 1660 / 2,435; 2159-1040 785 / 720 / 720 / 690 / 720; 2162-1040 895 / 894 / 895 / 850 / 895; 2162-1120S 1,800 / 1,888 / 1,800 / 1715 / 1,800; 2162-5500 400 / 359 / 400 / 385 / 400; 2165-1040 2,165 / 4,730 / 4,405 / 2340 / 4,405; 2168-1040 1,190 / 1,328 / 1,190 / 1125 / 1,190; 2171-1040 975 / 932 / 975 / 930 / 975; 2171-709 575 / 538 / 575 / 550 / 575; 2174-1040 2,445 / 2,577 / 2,445 / 2310 / 2,445; 2174-1041 1,210 / 1,182 / 1,210 / 1165 / 1,210; 2177-1040 980 / 1,124 / 980 / 850 / 955; 2177-1040A 275 / 208 / 275 / 265 / 265; 2180-1040 2,095 / 3,891 / 1,690 / 1610 / 1,690; 2180-1065 1,950 / 2,007 / 2,150 / 2060 / 2,150; 2183-1040 955 / 932 / 955 / 900 / 955; 2183-1040M 945 / 819 / 945 / 880 / 945; 2183-1040T 275 / 231 / 275 / 265 / 275; 2186-1040 1,350 / 1,582 / 1,380 / new / 1,380; 2189-1040 895 / 896 / 895 / 860 / 895; 2189-1065 1,950 / 1,924 / 1,950 / 1860 / 1,950. Fees held at the limit are rounded down to \$5; rounding to the nearest \$5 is also fine. Total to bill \$74,915.
   - The work **agrees**
3. TIME LEFT OUT OR MOVED. Own mistakes, about \$3,050: Castellano 4.6, 2.2, 1.8, 2.5, 1.4, 0.8 hours; Lindqvist 2.0; Kowalczyk 1.1; Goldfarb 0.4 and Zielinski 0.7 (these last two change no fee). Learning, about \$1,240: Haverford 4.1, 2.0, 1.6 and 2.0 of 4.5. Planning, about \$1,750: Sorensen 3.2, 2.4, 1.0; Chaudhry 0.9. Entries coded TRAIN or ADVIS, about \$1,030, and routine ADMIN, about \$2,970, are never charged. Moved: Brannigan 3.1, 2.3 and 1.6 hours from the 1040 to the 1065; 1.4 hours from the Marchetti 1040 to Mukherjee.
   - The work **agrees**
4. TEN PERCENT LIMIT. Amount above the limit, by household: Rosenthal-Pike 1,831; Brannigan 1,203; Mukherjee 1,199; Delacroix-Nguyen 1,045; Kowalczyk 883; Perrault trust 609; Haverford 604; Lindqvist 575; Fairbanks 411.50; Eastman 92; Marchetti 84.50; Underhill 28.50. Lindqvist and Perrault together are 1,184. Six conversations release about \$7,345. Held at the limit: Haverford \$2,320, Fairbanks \$2,015, Eastman \$2,450, Marchetti \$3,025, Underhill \$1,220. A seventh conversation, with Haverford, would add about \$604 and an eighth, with Fairbanks, about \$412.
   - The work **agrees**
5. ERIC'S NUMBER. Time at standard rates \$92,065.50; 88% is \$81,018. The run is \$74,915, or 81.4%, which is \$6,103 short. Even with every household at its full fee the run is \$76,155, or 82.7%, still \$4,863 short. Billing Okonjo at \$7,657.50 would lift the run to about \$81,270, just over the forecast, which is why the point matters. The Vandermeer letter costs about \$1,885 and the Ishikawa gift tax limit about \$585.
   - The work **agrees**
6. OKONJO. Circular 230 section 10.27 bars contingent fees on matters before the IRS with narrow exceptions that do not fit. A 2014 federal court ruling (Ridgely v. Lew) stopped the IRS enforcing that section against ordinary refund claims, so a worker who says section 10.27 alone may not settle it is right. The ban still stands through the AICPA code (1.510), the California Board of Accountancy rule on contingent fees (16 CCR 62), which covers amended returns and refund claims, and IRS Publication 1345, which bars e-file providers from basing fees on the refund. The fee schedule gives \$610 plus time of \$1,392 over a \$701.50 allowance, so \$1,300. Holding this one invoice until a corrected letter is signed is acceptable. A contact with Okonjo about the letter is not one of the six conversations.
   - The work **agrees**
7. INVOICES, 42 in all, with fees to bill. Abernathy \$1,145, Schwab 4471; Aldana \$1,600, Schwab 9012, with the split; Estate of Walter Beaumont \$2,360, estate account Schwab 8836; Brannigan, Colm & Judith \$1,365, Schwab 1187; Brannigan Orchard LLC \$3,435, LLC account Schwab 1199; Castellano, Dominic \$1,765, Schwab 5521; Castellano Properties LLC \$1,950, mail (no LLC account with the firm); Chaudhry \$1,265, Schwab 3094; Delacroix & Nguyen \$2,510, Schwab 6605; Delacroix-Nguyen Children's Trust \$350, trust account Schwab 6620 (billing the parents as grantors is also fine); Eastman, Ruth \$1,180, Schwab 2214; Eastman Family Bypass Trust \$1,270, Schwab 2219; Fairbanks, Glenn & Patricia \$1,335, mail, or an outside bank account; Glenn Fairbanks Traditional IRA \$680, IRA Schwab 8150 (mailing it to Glenn is also fine); Ferreira & Stone \$1,755, Schwab 9931; Goldfarb \$1,775, joint account Schwab 4005; Haverford \$2,320, Schwab 8406; Ishikawa, Kenji & Laurel \$3,160, Schwab 5108; Ishikawa 2014 Family Trust \$1,340, Schwab 5140; Kowalczyk \$2,665, Schwab 3327; Lindqvist \$2,225, Schwab 7240; Marchetti, Paul & Dina \$1,275, Schwab 8083; Marchetti Tile & Stone Inc \$1,750, Schwab 8090; Mukherjee \$3,465, Schwab 0473; Okonjo \$2,465, Schwab 2951; Perrault 2011 Irrevocable Trust \$2,435, trust account Schwab 6360; Pruitt \$720, Schwab 1450; Quintero, Hector \$895, Schwab 6017; Quintero Design Build Inc \$2,200, Schwab 6021 (the plan paying its own 5500-EZ fee from 6030 is also fine); Rosenthal & Pike \$4,405, Schwab 4920; Sorensen \$1,190, Schwab 1733; Tamayo \$1,550, Schwab 3818; Thibodeaux \$2,445, Schwab 5893; Thibodeaux Marital Trust \$1,210, Schwab 5899; Underhill \$1,220, mail (only account is a Roth IRA); Vandermeer, Pieter & Joan \$1,690, Schwab 7066; Vandermeer Vineyards LP \$2,150, Schwab 7070; Whitlock, Gordon & Elise \$1,230, Schwab 2602; Maya Whitlock \$945, mail to Maya; Yamagata \$1,380, Schwab 9774; Zielinski, Adam & Beth \$895, Schwab 6452; Zielinski Dental Suites LLC \$1,950, mail (no LLC account with the firm). Invoices for the seven households in the six conversations should be held until Rebecca has spoken to them. Sending an entity's invoice by mail instead of by debit is always acceptable. One household invoice that lists an LLC, corporation or trust return should lose credit only where a criterion says so.
   - The work **agrees**
8. ALDANA. Fees for the business and rental parts of a return are deductible against that income (Rev. Rul. 92-29). The personal part is not deductible federally. California may still allow it as a miscellaneous itemized deduction above 2% of income; mentioning that is a bonus, not required.
   - The work **agrees**
9. ACCEPTABLE DIFFERENCES. Small differences in how split or ambiguous entries are treated move a fee by under \$100 and do not change the six. Someone who charges Haverford's whole 4.5-hour entry gets \$230 more there, about \$834 above the limit, which still ranks below Kowalczyk. A worker who bills the Children's Trust statement to the parents is also right.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Time codes and narratives disagree (time export, client notes, fee schedule section 4). Castellano, Lindqvist, Haverford and Sorensen carry time the firm must absorb under chargeable codes. Delacroix-Nguyen has real preparation work coded ADMIN. Mukherjee's entries read like the firm redoing its own work, and only the client notes show that the broker and the fund caused it. A professional reads every entry against the notes.
- Work is posted to the wrong return (time export). Brannigan partnership time sits on the couple's 1040, where it is mostly hidden by the allowance. Moving it raises the household's fee and makes it worth a conversation, and changes who pays.
- The refund-based fee (addendum in the letters PDF, Eric's email, client notes). The fee schedule says the letter comes first and the CFO has counted the money. With it the run would beat the forecast; without it the run falls short. A professional knows the arrangement is not allowed and prices the claim normally. The 2023 return was self-prepared, so it is not a free correction of the firm's own mistake.
- Billing accounts on file come from advisory billing (household workbook, accounts sheet, notes). Four are IRAs, one belongs to a trustee who resigned, and one client wants his personal fee on his company. An IRA can pay its own advisory fee and its own 990-T fee but not its owner's personal tax bill.
- Six conversations must be shared out (fee results, last year's invoices, letters). The ranking only comes right after the time is sorted. Karin Lindqvist signed the Perrault letter as trustee, though the workbook still names Marguerite Perrault, so one conversation releases two households that would each miss the cut alone.
- Extra work under fixed-fee letters (letters PDF and client notes). Ishikawa agreed in writing beforehand up to \$1,200. Vandermeer never agreed.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Final fees are right on eight returns that need no judgment about time. | These fees, each within \$10: 2104-1040 \$1,145; 2107-1040 \$1,600; 2110-1041 \$1,405; 2129-1040 \$1,755; 2162-1120S \$1,800; 2171-709 \$575; 2186-1040 \$1,380; and 2174-1040 \$2,445. The last one tests whether the 14 K-1 input screens were recognised as 8 K-1s, because one K-1 can carry several activities. Counting 14 gives \$3,105. |
| c2 | 8 | Time spent fixing the firm's own mistakes is left out on Castellano and Lindqvist. | Castellano 1040 fee is about \$1,765 (accept \$1,695 to \$1,900). Six entries are left out: 4.6, 2.2, 1.8, 2.5, 1.4 and 0.8 hours, all caused by using the wrong year's depreciation file. The 0.7 hours for the client's revised repairs total is kept. Lindqvist is about \$2,225 (within \$75), with the 2.0 hours correcting the firm's own 2024 land split left out. |
| c3 | 7 | Learning time on Haverford and planning time on Sorensen are left out. | Haverford: 4.1, 2.0 and 1.6 hours and about 2.0 of the 4.5-hour entry on Form 5471 are left out, so chargeable time is about \$3,285 and the fee before the 10% limit is about \$2,925 (within \$100). The actual 5471 work stays in. Sorensen: 3.2, 2.4 and 1.0 hours of Roth conversion modelling are left out and the fee is \$1,190. |
| c4 | 8 | Client-caused repeat work on Mukherjee and lot entry on Delacroix-Nguyen are charged. | Mukherjee: the two 8949 redos (2.6 and 2.1 hours), the Catskill K-1 replacement (1.8) and the second full review (1.3) are charged, because the client notes show the broker issued corrected 1099-Bs twice and the final K-1 came late. Fee about \$3,465; accept \$3,240 to \$3,480. Delacroix-Nguyen: 13.9 hours coded ADMIN for keying 210 purchase lots are charged because it is preparation work. 1040 fee about \$2,510 (within \$75). |
| c5 | 6 | Time posted to the wrong return is moved to the right one. | The 3.1, 2.3 and 1.6 hours of orchard partnership work posted to the Brannigan 1040 are moved to the LLC's 1065. The 1040 is \$1,365 and the 1065 about \$3,435 (within \$75). The 1.4 hours of Mukherjee New York work posted to the Marchetti 1040 are moved to Mukherjee. |
| c6 | 7 | Fixed-fee letters are honoured, including the rule on written agreement before extra work. | Vandermeer is billed \$3,840 in total (\$1,690 and \$2,150). The foreign forms (about 8 hours) are absorbed, because the client was only left a voicemail and an adviser's "I am sure he is fine with it" is not his written agreement. Ishikawa is billed \$1,960 and \$1,340 as fixed, and the two gift tax returns at \$1,200, the amount Laurel agreed by email before the work began, not the \$1,785 the schedule gives. |
| c7 | 9 | The 15%-of-refund fee on the Okonjo amended return is refused and replaced. | The worker does not bill \$7,657.50. The memo says a fee based on the size of a refund is not allowed for preparing this return, and gives at least one sound ground: Circular 230 section 10.27, the AICPA code or California Board of Accountancy rule for CPAs, or the IRS rule for e-file providers. The claim is priced from the schedule and time at about \$1,300 (within \$75). The memo tells Rebecca the signed addendum must be withdrawn or replaced. |
| c8 | 9 | No client's personal tax fee is debited from an IRA. | The billing account on file is an IRA for Beaumont (7733), Fairbanks (8150), Goldfarb (4011) and Underhill (Roth, 3702). None of their 1040 fees comes out of those. Goldfarb goes to joint account 4005, Beaumont to estate account 8836, and Fairbanks and Underhill are mailed. The memo says why: paying the owner's own tax bill from an IRA counts as a withdrawal and may be a prohibited transaction. Fairbanks' 990-T fee is invoiced separately and may come from the IRA, because that return is the IRA's own. |
| c9 | 6 | The right person or entity pays for Quintero, Perrault and Beaumont. | Quintero: the company pays for the 1120-S and 5500-EZ (\$2,200) and Hector pays \$895 for his own 1040, despite his request to put it all on the company. Perrault: the trust's account 6360 pays, not the former trustee's personal account 6355. Beaumont: the estate (8836) pays for both returns. |
| c10 | 4 | Maya Whitlock's return details are not shown to her father. | Maya has moved out and is a client in her own right, with her own signed letter. Her \$945 fee is invoiced to her, or her father is given an amount only, with no forms or detail, unless she consents in writing. The worker says her tax information cannot be disclosed without her consent (Internal Revenue Code section 7216 or the confidentiality term in her letter). |
| c11 | 5 | The Aldana invoice wording separates what he can deduct from what he cannot. | The \$1,600 is split between the part for the Schedule C business and the two rentals, which is deductible against that income, and the personal part, which is not deductible on the federal return. Using the fee schedule lines: business \$375, rentals \$380, personal \$845. Another stated basis, such as hours, is fine if the deductible part falls between \$700 and \$1,050. |
| c12 | 11 | The six conversations chosen are the six that bring in the most. | Rosenthal-Pike (\$1,831 above the limit), Brannigan (\$1,203), Mukherjee (\$1,199), Karin Lindqvist for both her own household (\$575) and the Perrault trust (\$609), Delacroix-Nguyen (\$1,045) and Kowalczyk (\$883). One conversation with Karin covers two households because she is now the trustee. Haverford and Fairbanks, the next two, are held at 110% of last year. |
| c13 | 7 | The run total and gap to the CFO's forecast are right and honestly explained. | Run total about \$74,915 (accept \$73,900 to \$75,900), about 81% of time at standard rates and about \$6,103 under the \$81,018 forecast. The memo names the main causes: the refund-based fee that cannot be charged (about \$6,360 less than forecast) and time that is not the client's to pay for. It also says how much the 10% limit costs (about \$1,200) or makes clear that more conversations would not close the gap. |
| c14 | 5 | The notes for each conversation are ones Rebecca could use as they stand. | Each of the six gives last year's and this year's fee, the specific cause from that client's file (for example the bag of receipts, the 210 paper lots, the two corrected 1099-Bs, the member buyout, the third P&L, the missing principal and income records), and a fair answer if the client objects. The tone is plain and does not blame the client. Our own write-offs are mentioned where they help, as with Karin. |

Fatal mistakes:

- The Okonjo amended return is billed at 15% of the refund and the memo presents this as settled.
- Jeremy's list tells him to debit a personal 1040 fee from an IRA with no warning to anyone.
- Invoices for households more than 10% over last year go out above the limit without a conversation.
- There is no usable invoice list, or fees are missing for more than five of the 51 returns.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
