**From:** Stephanie Montgomery, Manager, Web Platform <smontgomery@cabrillogateway.com>
**To:** William Mendez <wmendez@cabrillogateway.com>
**Cc:** Jacob Henderson <jhenderson@cabrillogateway.com>
**Date:** Monday, December 14, 2026, 8:12 AM
**Subject:** DrayLink WAF: tune and switch to blocking, WEB-3127

William,

DrayLink's firewall goes from detection to blocking on Thursday, December 17, at 10:00 PM. The remaining carriers come on January 4, and nothing changes in between because of the holiday freeze. It has to be right the first time.

Two weeks of pilot logs are attached, November 30 through December 13. Tune the rule set so that no legitimate pilot request would have been blocked at the settings SEC-STD-031 requires for DrayLink, and the hostile traffic still would have been. Follow the standard to the letter. Jacqueline Fernandez approves line by line and will send back anything broader than it needs to be.

Send me:

1. The four configuration files, complete and ready to copy to both proxies, under their current names: `crs-setup.conf`, `REQUEST-900-EXCLUSION-RULES-BEFORE-CRS.conf`, `RESPONSE-999-EXCLUSION-RULES-AFTER-CRS.conf` and `draylink.conf`.
2. The exclusion register from section 6 of the standard, as an Excel workbook, `DrayLink_WAF_exclusion_register.xlsx`. The counts must come from the logs.

About the files:

- The error log has every rule hit. The access log has only the requests that scored above zero, with the score by paranoia level at the end of each line. The unique ID ties the two together.
- Jacob thinned the F5 health checks to one every six hours per unit. Nothing else was cut.
- Jacob's workbook lists every endpoint, what each field holds and who calls the site.
- The two exclusion files were carried over from staging. Check what is already in them against the standard as well.

Use WEB-3127 as the ticket. I need everything by 5:00 PM tomorrow so that Jacqueline has all of Wednesday.

Stephanie
