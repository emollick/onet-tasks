# /etc/postfix/virtual.d/maumeebendlinen.com
# Maumee Bend Towel & Linen Co., project ACQ-2026-02.  Hosted per IS-214.
# Addresses not listed are refused (550 5.1.1).  No catch-all.

# --- role addresses (IS-214 section 5.4)
postmaster@maumeebendlinen.com          hostmaster@springwellslinen.com
abuse@maumeebendlinen.com               hostmaster@springwellslinen.com
hostmaster@maumeebendlinen.com          hostmaster@springwellslinen.com
webmaster@maumeebendlinen.com           webmaster@springwellslinen.com

# --- people
jrojas@maumeebendlinen.com              jorge.rojas@springwellslinen.com
jorge@maumeebendlinen.com               jorge.rojas@springwellslinen.com
plantmanager@maumeebendlinen.com        jorge.rojas@springwellslinen.com
kmensah@maumeebendlinen.com             kelly.mensah@springwellslinen.com
kelly@maumeebendlinen.com               kelly.mensah@springwellslinen.com
officemanager@maumeebendlinen.com       kelly.mensah@springwellslinen.com
myang@maumeebendlinen.com               marcus.yang@springwellslinen.com
marcus@maumeebendlinen.com              marcus.yang@springwellslinen.com
routesupervisor@maumeebendlinen.com     marcus.yang@springwellslinen.com
lsmith@maumeebendlinen.com              leilani.smith@springwellslinen.com
leilani@maumeebendlinen.com             leilani.smith@springwellslinen.com
# Mr. Griffin has left; his mail goes to Mr. Rojas
rgriffin@maumeebendlinen.com            jorge.rojas@springwellslinen.com
robert@maumeebendlinen.com              jorge.rojas@springwellslinen.com
owner@maumeebendlinen.com               jorge.rojas@springwellslinen.com
president@maumeebendlinen.com           jorge.rojas@springwellslinen.com

# --- office
info@maumeebendlinen.com                tol-office@springwellslinen.com
contact@maumeebendlinen.com             tol-office@springwellslinen.com
hello@maumeebendlinen.com               tol-office@springwellslinen.com
billing@maumeebendlinen.com             tol-billing@springwellslinen.com
statements@maumeebendlinen.com          tol-billing@springwellslinen.com
invoices@maumeebendlinen.com            tol-billing@springwellslinen.com
ar@maumeebendlinen.com                  tol-billing@springwellslinen.com
receivables@maumeebendlinen.com         tol-billing@springwellslinen.com
collections@maumeebendlinen.com         tol-billing@springwellslinen.com
ap@maumeebendlinen.com                  ap-invoices@springwellslinen.com
payables@maumeebendlinen.com            ap-invoices@springwellslinen.com
vendors@maumeebendlinen.com             ap-invoices@springwellslinen.com
payroll@maumeebendlinen.com             payroll@springwellslinen.com
hr@maumeebendlinen.com                  hr@springwellslinen.com
# jobs@ and careers@ do not follow hr@
jobs@maumeebendlinen.com                recruiting@springwellslinen.com
careers@maumeebendlinen.com             recruiting@springwellslinen.com
purchasing@maumeebendlinen.com          procurement@springwellslinen.com
buyer@maumeebendlinen.com               procurement@springwellslinen.com

# --- customers
orders@maumeebendlinen.com              tol-orders@springwellslinen.com
order@maumeebendlinen.com               tol-orders@springwellslinen.com
linenorders@maumeebendlinen.com         tol-orders@springwellslinen.com
service@maumeebendlinen.com             tol-service@springwellslinen.com
customerservice@maumeebendlinen.com     tol-service@springwellslinen.com
cs@maumeebendlinen.com                  tol-service@springwellslinen.com
shortages@maumeebendlinen.com           tol-service@springwellslinen.com
sales@maumeebendlinen.com               tol-sales@springwellslinen.com
quotes@maumeebendlinen.com              tol-sales@springwellslinen.com
newaccounts@maumeebendlinen.com         tol-sales@springwellslinen.com
sales2@maumeebendlinen.com              tol-sales@springwellslinen.com
dispatch@maumeebendlinen.com            tol-dispatch@springwellslinen.com
afterhours@maumeebendlinen.com          tol-dispatch@springwellslinen.com
# emergency@ goes to Dispatch and to Mr. Yang, both
emergency@maumeebendlinen.com           tol-dispatch@springwellslinen.com, marcus.yang@springwellslinen.com

# --- plant
receiving@maumeebendlinen.com           tol-receiving@springwellslinen.com
shipping@maumeebendlinen.com            tol-receiving@springwellslinen.com
cartroom@maumeebendlinen.com            tol-receiving@springwellslinen.com
maintenance@maumeebendlinen.com         tol-maintenance@springwellslinen.com
boiler@maumeebendlinen.com              tol-maintenance@springwellslinen.com
facilities@maumeebendlinen.com          tol-maintenance@springwellslinen.com
washfloor@maumeebendlinen.com           tol-production@springwellslinen.com
tunnelwasher@maumeebendlinen.com        tol-production@springwellslinen.com
finishing@maumeebendlinen.com           tol-production@springwellslinen.com
ironers@maumeebendlinen.com             tol-production@springwellslinen.com
mending@maumeebendlinen.com             tol-production@springwellslinen.com
nightshift@maumeebendlinen.com          tol-production@springwellslinen.com
2ndshift@maumeebendlinen.com            tol-production@springwellslinen.com
inventory@maumeebendlinen.com           tol-inventory@springwellslinen.com
parlevels@maumeebendlinen.com           tol-inventory@springwellslinen.com
par@maumeebendlinen.com                 tol-inventory@springwellslinen.com
safety@maumeebendlinen.com              safety@springwellslinen.com, jorge.rojas@springwellslinen.com
osha@maumeebendlinen.com                safety@springwellslinen.com, jorge.rojas@springwellslinen.com

# --- routes (new numbers run out of step with the old from route 10 on)
route01@maumeebendlinen.com             tol-route601@springwellslinen.com
route02@maumeebendlinen.com             tol-route602@springwellslinen.com
route03@maumeebendlinen.com             tol-route603@springwellslinen.com
route04@maumeebendlinen.com             tol-route604@springwellslinen.com
perrysburg@maumeebendlinen.com          tol-route604@springwellslinen.com
route05@maumeebendlinen.com             tol-route605@springwellslinen.com
route06@maumeebendlinen.com             tol-route606@springwellslinen.com
route07@maumeebendlinen.com             tol-route607@springwellslinen.com
bowlinggreen@maumeebendlinen.com        tol-route607@springwellslinen.com
route08@maumeebendlinen.com             tol-route608@springwellslinen.com
route09@maumeebendlinen.com             tol-route609@springwellslinen.com
route10@maumeebendlinen.com             tol-route609@springwellslinen.com
route11@maumeebendlinen.com             tol-route610@springwellslinen.com
route12@maumeebendlinen.com             tol-route611@springwellslinen.com
monroe@maumeebendlinen.com              tol-route611@springwellslinen.com
route14@maumeebendlinen.com             tol-route612@springwellslinen.com
route15@maumeebendlinen.com             tol-route613@springwellslinen.com
route16@maumeebendlinen.com             tol-route612@springwellslinen.com
routespare@maumeebendlinen.com          tol-dispatch@springwellslinen.com
swing@maumeebendlinen.com               tol-dispatch@springwellslinen.com

# --- groups, written out as the members' new mailboxes, each once
managers@maumeebendlinen.com            jorge.rojas@springwellslinen.com, kelly.mensah@springwellslinen.com,
                                        marcus.yang@springwellslinen.com, leilani.smith@springwellslinen.com
healthcare@maumeebendlinen.com          tol-service@springwellslinen.com, leilani.smith@springwellslinen.com,
                                        tol-route604@springwellslinen.com, tol-route607@springwellslinen.com
hospitals@maumeebendlinen.com           tol-service@springwellslinen.com, leilani.smith@springwellslinen.com,
                                        tol-route604@springwellslinen.com, tol-route607@springwellslinen.com
plantfloor@maumeebendlinen.com          tol-production@springwellslinen.com, tol-maintenance@springwellslinen.com
oncall@maumeebendlinen.com              tol-maintenance@springwellslinen.com, tol-dispatch@springwellslinen.com,
                                        jorge.rojas@springwellslinen.com
drivers@maumeebendlinen.com             tol-route601@springwellslinen.com, tol-route602@springwellslinen.com,
                                        tol-route603@springwellslinen.com, tol-route604@springwellslinen.com,
                                        tol-route605@springwellslinen.com, tol-route606@springwellslinen.com,
                                        tol-route607@springwellslinen.com, tol-route608@springwellslinen.com,
                                        tol-route609@springwellslinen.com, tol-route610@springwellslinen.com,
                                        tol-route611@springwellslinen.com, tol-route612@springwellslinen.com,
                                        tol-route613@springwellslinen.com, tol-dispatch@springwellslinen.com,
                                        marcus.yang@springwellslinen.com
