# /etc/postfix/virtual.d/lapeertowel.com
# Lapeer Towel Supply, project ACQ-2025-03.  Hosted per IS-214.
# Addresses not listed are refused (550 5.1.1).  No catch-all.

# --- role addresses (IS-214 section 5.4)
postmaster@lapeertowel.com      hostmaster@springwellslinen.com
abuse@lapeertowel.com           hostmaster@springwellslinen.com
hostmaster@lapeertowel.com      hostmaster@springwellslinen.com
webmaster@lapeertowel.com       webmaster@springwellslinen.com

# --- company mailboxes
info@lapeertowel.com            flt-office@springwellslinen.com
office@lapeertowel.com          flt-office@springwellslinen.com
orders@lapeertowel.com          flt-orders@springwellslinen.com
accounting@lapeertowel.com      ap-invoices@springwellslinen.com, flt-billing@springwellslinen.com
route1@lapeertowel.com          flt-route411@springwellslinen.com
route2@lapeertowel.com          flt-route412@springwellslinen.com
route3@lapeertowel.com          flt-route412@springwellslinen.com

# --- groups
drivers@lapeertowel.com         flt-route411@springwellslinen.com, flt-route412@springwellslinen.com
