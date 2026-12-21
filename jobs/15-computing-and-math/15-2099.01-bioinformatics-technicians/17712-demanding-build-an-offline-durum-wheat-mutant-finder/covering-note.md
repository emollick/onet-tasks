Kelly,

The finder is built and all twelve requests are answered from it. I tested it in Chrome with the network off; please try it once on a field laptop, and in Edge, before the crossing meeting.

**Hold these bookings until the requester has read the answer:**
- **Mason, PPO-A1 (4):** JM1513 is not a knockout. Its change repairs the splice site. Use JM1381.
- **Justin, GW2-A1 (3):** there are two independent knockouts, not three: JM1000 and JM1084. JM1001 is a sister plant of JM1000 with the same mutation.
- **Wei, ASN2-A1 (5):** JM1414 is not reliable, because a second form of the gene's message skips its stop. JM0741 is the only one to count on, and it needs a PCR check first.
- **Wei, NAM-A1 (6):** W112X is JM1231, a real knockout. R203 is most likely our R241, in JM0225, and is not a sure knockout. No line has Q315*.
- **Dakota, Mlo-1 (8):** JM0725 needs 12 seeds and the store can give 9. Use JM0790 instead.
- **Raymond, tray (12):** SBE2a, Lpx-1 and Sgp-1 fit in 16 of the 18 cells. GW2 needs 15 and waits.

The other six were met as asked:
- **Mason, SBE2a (1):** cross JM0661 with JM1073.
- **Mason, Lpx-1 (2):** start from JM0192. The raw calls also show an Lpx-1 stop in 44 other lines, which is a false call. The finder marks these so nobody grows them.

**Check:** I worked out every mutation effect and seed number a second time with separate code. It disagreed in six cases. I looked at each and kept the finder's version.

**Limits:**
- Knockouts are predicted from DNA, so every plant still has to be genotyped before crossing.
- The page does not know about seed drawn after the 23 November count. Rebuild it after each count.
- The rebuild is one command. I tested it on a made-up release 4.

**Question for you and Graciela:** should destroyed splice sites count as sure knockouts? I kept them apart under "Might be", because DNA alone cannot show how the cell will splice around them. Counting them would move some lines up, such as JM1116 for PPO-A1, at the risk of a wasted season.

Files are in output/:
- mutant_finder.html
- build_finder.py
- request_answers.xlsx
- finder_note.docx
