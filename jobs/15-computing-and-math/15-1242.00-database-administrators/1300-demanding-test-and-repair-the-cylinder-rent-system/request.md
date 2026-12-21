**From:** Scott Richards, IT Director, Blackland Gas & Welding Supply
**To:** Samuel Snyder, Database Administrator
**Cc:** Nancy Wang, Controller
**Date:** Thursday, April 2, 2026, 1:12 PM
**Subject:** CylTrack: posting and rent, needed by Monday 8 AM

Samuel,

March cylinder rent is supposed to go to customers at noon Monday and Nancy won't release it. Leilani has six disputes open, Monique's March 31 count doesn't agree with the screen, and nobody has properly tested CylTrack since it went live in January. That's yours now, ahead of everything else.

Test the nightly posting and the rent run against the live data. Fix the programs. Put the books right from go-live. Then give us March rent we can send.

Everything is in the folder: this morning's copy of the database, the programs, the job log, the cylinder rules, the count, the help desk list and the emails from Leilani, Nancy and Monique.

I want three things back.

1. **cyltrack_fix.zip**
   - the corrected programs, same file names and same command lines, because cron and AR call them that way
   - one repair script that I can run on an untouched copy of this morning's database
   - your tests, runnable with one command, so I can see them fail on the old programs and pass on the new
   - the repaired cyltrack.db, with the new March draft in it
   - a short README with the order to run things in on cyl02 and how to back out

2. **march_rent.xlsx**
   - March rent by customer and gas group, next to this morning's draft
   - the credits due for January and February, and the list Nancy asked for
   - every correction you posted to the ledger and why
   - the count, reconciled

3. **memo.docx**, two pages at most, to me and Nancy
   - what was wrong and what it did to the money
   - an answer on each of Leilani's six that she can use with the customer
   - whether we can release March
   - anything one of us has to decide

cyl02 runs Python 3.11 and SQLite. Nothing else gets installed on it.

I'm on a plane this afternoon and in Houston tomorrow, so don't wait on me. Use your judgment and tell me what you assumed.

Scott
