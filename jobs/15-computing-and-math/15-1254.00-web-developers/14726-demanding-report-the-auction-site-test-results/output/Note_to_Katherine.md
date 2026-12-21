# Note to Katherine: house business, not for the report

Friday, May 22, 2026

Katherine,

The report and the workbook go with this. These are the things I kept out of the report, most urgent first.

## 1. The test site emailed real customers on Monday. Three need a call before Sunday.

From 8:55 am to 2:20 pm on Monday, May 18, the test site was running on a copy of the live database with the mail safeguard off. It sent 41 emails to 26 real customers.

**Three people were told they had been outbid, and it was only us testing.** Each got the email twice:

| Bidder no. | Lot | Time Monday |
|---|---|---|
| b3311 | 1187 | 9:55 am |
| b2870 | 1204 | 10:15 am |
| b3054 | 1212 | 10:40 am |

Those lots close Sunday, May 24 at 7 pm, going by the test copy. Please have someone:

- Check on the live site whether any of the three raised a bid after those times. If so, offer to take the raise off.
- Call all three and tell them to ignore the email.
- Go through the names Billy took. The phone rang twice on Monday afternoon with people asking about a lot in the live sale, and this may be why.

**The other 35 emails were "closing soon" reminders** to 25 customers (two of the three above got those too). A short apology would cover them. I can't see from the log where the links in them went. The addresses are in `mail_log_staging.csv`, Monday 9:55 to 10:43 am.

**Ask Chidi** to confirm that the copy of 1,863 customer records is off the test site, and not to load live data there again without the mail safeguard on. He said the test data is back. The log shows the safeguard was back on from 2:20 pm. He may not know the emails went out, because his notes don't mention them.

You may want to ask Patrick, as a lawyer, whether anything more is owed to those customers. I left it out of the report because it isn't about the Overbeck sale.

## 2. Things only you can do, by date

- **Today: get the Defects tab to Chidi tonight.** Without it there is no corrected version on Tuesday, and the answer is the current site.
- **Today: ask Patrick for Ronald's written consent to fixed closing times**, as a standby. The report says we need it, so it is better if he hears it from you first.
- **Today: read the report before it goes to Patrick.** It names the faults plainly and says where we'd fall short of our own rule.
- **Before Thursday: ask Patrick to check the exact wording on late bids.** His email says a late bid "extends the lot by three minutes". Our terms say the lot closes three minutes *after the bid*. Those aren't the same thing, and I haven't seen the agreement. I went with our terms.
- **Before Thursday: ask Chidi whether the Overbeck catalog can be loaded on both sites**, so either one can open Friday.
- **Before opening: a line in the sale terms** saying card payment may not be available. The printed terms say it is.

## 3. Ellen

Patrick says Ronald's sister Ellen is blind and plans to bid on the Rookwood. I didn't name her in the report because it may go to the other beneficiaries.

Today the new site would not tell her she'd been outbid. That fix is on Chidi's list and gets tested Thursday at 9. Nobody has tried the **current** site with a screen reader, so if we fall back to it, I can't say she could use it. I'd offer her phone bidding either way, through Patrick, next week.

## 4. Hours

The plan has five minutes to spare for Stephanie and Billy, and five for Martha. **If you can let me off the printed catalog for two hours on Wednesday,** I can run Chrome on Windows and the iPhone (DEV-01 and DEV-05). That takes the first item off the list you'd be accepting. I'd need to borrow Billy's iPhone while he's on the Galaxy at noon.

We also need Hector's Galaxy from noon to 1 on Wednesday, and your iMac here by 10:40 on Thursday.

## 5. A quiet word with a few people

- **Billy:** his count of 63 passed matches the sheets. The report says 35 because most of the rest went out of date or turned on records he couldn't see.
- **Martha:** her premium recheck wasn't a mistake. The old version was back on the site that morning and nobody told her. On the Kentucky penny, the site was right: our rules round each lot first. She should know before Wednesday, so she doesn't mark it wrong again.
- **Chidi:** two of his changes caused new trouble, and "nothing to run again" on the rounding change wasn't so. On the bid steps, our own test plan told him the wrong number. I'd ask him to write down everything he touches this time, however small.

Alan
