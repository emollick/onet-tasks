**#tidegate-build**

**Maxine Carroll** 9:06 AM, Thursday, July 9, 2026
Good morning! The TideGate servers are racked, patched, and empty, and I would love you to be the one who sets them up. Could you write the configuration for all nine: the two load balancers, the three application servers, the three database servers, and our piece on the backup server?

**Maxine Carroll** 9:09 AM
Glenda's functional spec says what they have to do. The vendor guide, our Linux standard, Tyler's host and network details, and the June numbers from the pilot are in the folder too, along with the vendor's sample files and what the old load balancers run today.

**Luis Gardner** 9:14 AM
Hi! From the database side: please include any SQL we run once at build, with a note of which server it goes on. gw-db02 and gw-db03 will be copied from gw-db01 with pg_basebackup, then get your files on top. I put a month of WAL positions in there as well, since you'll want real numbers.

**Tyler Haddad** 9:17 AM
I'm loading these Monday the 20th and I'll put them on exactly as you send them. Whole files please, not snippets. One zip, a folder for each server, laid out the way the standard says.

**Maxine Carroll** 9:21 AM
And a build note with it, please, in Word, three pages at most. Luis and Glenda will read it before Tyler starts. I'd like to see how you got to the sizes, anything you decided that we should know about, and anything the duty engineer needs to know on a bad night.

**Maxine Carroll** 9:22 AM
If you have to make a call on something, make it and say why in the note. I'm traveling until the 16th and Luis is out from tonight, so we'll be slow to answer. The zip and the note by end of day Wednesday would be wonderful. Thank you so much for taking this on, it's a big one and I'm really glad it's you.
