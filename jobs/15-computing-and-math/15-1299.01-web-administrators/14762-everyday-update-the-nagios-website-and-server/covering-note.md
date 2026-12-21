Lars, the five updated files are in `nagios_config_2026-04-20.zip`, under their existing names. They cover the 8 live servers, the LedgerLane payment site and 58 checks. Earl and the retired servers, sites and checks are out.

I had no Nagios here, so your syntax check on Thursday will be the first real run. I did compare every server, site, process, port, file system and contact against the inventory and IT-07 with a script, and they all match.

**On Thursday**
1. **Please copy `nrpe_tmr.cfg` to the servers and restart NRPE before you load Nagios.** The other way round, the new checks fail and send alerts. The current setup still works with the new file.
2. **Please confirm that NRPE is on tmr-db01.** It was rebuilt in March and is not on your list of servers with NRPE installed.
3. Certificate checks stay "pending" until their first slot. They run at about 9:00 and 15:00, because notices can only go out in office hours.

**Response limits (seconds)**

| Site | WARNING | CRITICAL |
|---|---|---|
| schedule | 1.0 | 2.0 |
| reporters | 1.0 | 2.0 |
| www | 1.5 | 3.0 |
| exhibits | 2.0 | 4.0 |
| portal | 2.5 | 5.0 |
| pay | 3.0 | 6.0 |
| transcripts | 3.5 | 7.0 |

**Tammy:** you and Mary are both on the portal and scheduling alerts. IT-07 sends owners an email only at CRITICAL, in office hours. On April 7 the portal took 7.6 seconds or more from 9:45 to 11:15, so you would both have been told that morning.

**My choices, where IT-07 is silent**
- **Payment site:** it has no separate up/down check. If Nagios marked the vendor's server down, it would hold back Bernice's alert. The site check covers an outage.
- **Flap detection:** this is off. It holds back alerts and recoveries when something goes up and down repeatedly.

**Questions for Lars**
1. Is it acceptable that a recovery outside a tier's alert hours is not sent? IT-07 says recovery is always reported, but Nagios drops it. For example, a Tier 2 fault reported at 18:45 and fixed at 19:30 sends no recovery notice. I kept the alert hours.
2. Should owners hear when a whole server is down? Under IT-07 only the server alert goes out, and owners do not receive those. If tmr-app01 fails completely, Tammy and Mary get nothing from Nagios. I followed the standard, so for now I would have to tell them myself.
