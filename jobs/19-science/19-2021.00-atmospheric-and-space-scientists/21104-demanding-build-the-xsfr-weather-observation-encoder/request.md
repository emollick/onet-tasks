**#met-desk, Friday 20 November 2026**

**Janet Graham** 8:12 AM
Rachel, the XSFR encoder is yours. I need a program that turns our minute files into proper METARs and SPECIs. Customers' ground stations read these with software, so every character has to be right.

**Janet Graham** 8:14 AM
Use the 17, 18 and 19 November files as the first run. All three days, 0000Z on the 17th to 2359Z on the 19th. The 16th is in there for lead-in only, don't send me reports for it. Pawnee Aerial had aircraft tied down here through all of it and they get the coded file for their test record.

**Aaron Wang** 8:21 AM
Files are in the folder: logger and PWX files for four days, the ICD (Rev C, go by that and FMH-1), site data sheet, and the tech log for November.

**Janet Graham** 8:26 AM
What I want back:
1. The program. Python 3, standard library only, the control PC has nothing else on it and no internet. It runs as
`python xsfr_encode.py <input folder> <first day> <last day> <output file>`
with days as YYYYMMDD. It has to work on any other days in the same format, because I will be running it on them. No dates or station constants buried in the code. Put those in a config file next to it.
2. `xsfr_obs.txt`, the coded reports for the three days, straight out of the program. No hand edits.
3. A cover note to me, one page, Word or PDF. Tell me which reports have something left out or thrown away and why, and what I have to decide before this goes live on 1 December.

**Janet Graham** 8:27 AM
I don't want a number in there that we can't stand behind. I also don't want good data missing because the program got nervous.

**Janet Graham** 8:29 AM
Tuesday noon.

**Rachel Guerrero** 8:31 AM
Got it.
