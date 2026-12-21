**#infosec-eng** | Tuesday, May 12, 2026

**Grace Myers** 9:52 AM
@Madison need you on the spoofing thing today. another shareholder got a fake "new payment portal" email from billing@ our domain, five since April. Scott wants it stopped and he's right, DMARC has sat at p=none since 2024

**Grace Myers** 9:55 AM
what I agreed with him:
- Thu May 14 window: get our own senders passing
- Thu May 28: quarantine
- Thu June 18: reject

we can't lose real mail on the way. statements go out on the 1st, if those land in junk I'll be hearing about it till Christmas

**Zachary Green** 10:01 AM
I'm the one pushing DNS. for Thursday pls give me the full zone file ready to load, not a list of edits. start from yesterday's export. the two later ones I'll do by hand from the CR so put the exact records in there

**Grace Myers** 10:06 AM
so two things:
1. updated zone file for May 14
2. one change request covering all three windows, on Diane's template (Word)

CAB is tomorrow at 2, Diane chairs and reads every line. she'll ask what happens to each sender and how we back out of each step

**Grace Myers** 10:08 AM
in the folder: zone export, Zach's lookups, last 30 days of DMARC reports, Tyrone's sender list, vendor answers (all in his email), CR template

oh and Frances says the doormen's schedule emails keep going to junk, has to be the same mess. fix that too

walking into budget, back around 3. need both by end of day
