**Ticket HD-2231**
**Opened:** Tue 13 Oct 2026, 8:12 am
**From:** Samantha Reed, Support Manager (sreed@crosstimbersbilling.com)
**To:** Security engineering
**Priority:** High
**Due:** Fri 16 Oct, noon
**Subject:** Login attack detector for the customer portal

Build us a tool that reads the portal auth log every night and writes helpdesk tickets when somebody is attacking logins. In September we found it by hand, two days late.

It has to catch:

1. One source working through a lot of logins, on the login page or the forgot-password form.
2. The same thing spread over many addresses so no single one looks bad.
3. Somebody hammering one login, staff especially.
4. Every account they got into, and what they changed.

Requirements:

- Python 3.11, standard library only. The log host has no internet and no pip.
- Takes one or more log files on the command line. Cron will hand it the last three daily files at 1:15 am.
- Reads both log layouts (6.3 and 6.4).
- Thresholds go in a config file, not the code. Set them from the two logs attached and note beside each one why it is what it is. Read known sources from our CSV.
- Run on the September log, it finds everything in Piotr's INC-2026-03 notes.
- Stays quiet about district offices, kiosks and customers who can't remember a password. There are two of us on support. Salt Creek went live on the 8th, so expect a lot of honest failures that day.
- Output is the helpdesk import CSV. Theresa's format is attached.

Hand over one zip with:

- the script (.py) and its config file
- the tests (.py)
- the import CSV from running it on 5–11 October
- a README (.md), one page, so Michael Carlson can run it and tune it when you're out

I load the October file Friday afternoon and Theresa starts calling customers from it, so it has to be right.

Samantha
