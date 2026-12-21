Hassan, all three are done: the feed script, the first feed file and the filled-in worksheet. The feed passes Swatchline's schema. I also checked every price, coverage, weight and stock status in it against your exports.

**Before it goes out:** the feed is stamped 11 December 2026, because that's what the clock on this machine says. If that's wrong, run the script once on feeds01 with the September 14 exports and send that file instead. Only the stamp should change.

**What's in the feed:** 26 products and 129 variants. 92 are in stock, 16 on backorder and 21 made to order, and 107 have a sample button.

**Left off, for Omar (both are on the Exceptions tab):**
- **Balboa Plank, Walnut (BLB-0848-WAL):** it has no ERP item yet.
- **Crema Limestone (CRL-1224H-CRM):** it has no photo on the site. I take this to be Judy's "one other thing".

Each will join the feed the night after its gap is filled.

**For Judy to look at:**
- **Colors:** two were close calls. Ash went to gray, even on the wood-look Balboa plank, and Limewash went to white rather than cream.
- **What we don't send:** the Supplier tab gives Swatchline a short reason for each range we leave out. The wording is mine, so she should be happy with it.

**About the script:**
- **Odd items:** it skips them and lists them in the nightly email.
- **No feed at all:** it writes nothing if an export is missing or cut off, if over 20% of variants can't be completed, or if the feed shrinks by more than 25% overnight. Swatchline then keeps the previous night's data. If a big drop is real, add `--force`.
- **Older feeds:** I couldn't tell whether the 02:00 job clears the folder after sending. The script renames earlier feeds to `.xml.old` so they don't go out twice, and keeps the last 14.
- **Not tested here:** I only had Python 3.13, so I checked the syntax against 3.9 but haven't run it on that version. I also couldn't open any image links. The `.jpg` addresses rely on your note that the originals are always there.

Don't turn on the cron job until we've approved Swatchline's staging site. They only start nightly loading after that.

Good luck with the warehouse project, and thanks for the snacks.

Files are in output/:
- swatchline_feed.py
- SL-40718_full_20260914.xml
- swatchline_field_mapping_worksheet.xlsx
