# Build the coho broodstock genetics database: what the team of AIs handed in

[The task itself, and the first try](../../../jobs/15-computing-and-math/15-2041.01-biostatisticians/16259-demanding-build-the-coho-broodstock-genetics-database/) · [the team of AIs](../../README.md) · [all the folders](../README.md)

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work, revised it and graded it, and no person has checked it.

This is the work as it stood after the second round of reviewers. The first try, the request and the files that came with it are on [the page of the task](../../../jobs/15-computing-and-math/15-2041.01-biostatisticians/16259-demanding-build-the-coho-broodstock-genetics-database/). What the reviewers asked for, and what the AI said it did about each point, are in [the tables](../../../data/factory_points.csv).

## The files

Files ([all of them as text](handed-in-as-text.md)):

- [load\_register.xlsx](output/load_register.xlsx) · Excel workbook, 82 KB
- [memo.docx](output/memo.docx) · Word document, 41 KB
- [taraa\_broodstock.sqlite](output/taraa_broodstock.sqlite) · SQLite database, 9.7 MB

## The covering note the AI wrote with it

Dear Frances,

I have built the database, the load register and the two-page memo. The database can go to Kasilof now. By my estimate it gives both parents for 93% of the fish our crosses should still send home. Re-typing the twelve fish below should raise that to 96%.

Expect about one fish in six at the rack to be unassigned this autumn. Some come from crosses with a parent missing from the file, and more will probably fit none of our cards.

**What the database holds**
- The logs' 1,523 fish numbers belong to 1,514 fish, because nine males were numbered twice.
- Of these, 1,458 have a genotype released to Kasilof. Another 25 are held, and 31 never had a clip taken.
- Both parents are released for 827 of the 884 crosses.

**Errors that would have produced wrong parents, now corrected**
- One archive plate was read upside down.
- Two columns of a 2025 plate were interchanged.
- Three Kachemak markers were reported in the wrong letters.
- Nine wells held the wrong or mixed DNA, and I have held them back.

**How well our own fish trace**
- For 819 released fish of 2021 to 2025, the scale age puts their parents in our 2019 to 2023 crosses. Of these, 676 trace to a pair on a card, and the card year agrees with the scale every time.
- The other 143 do not trace. About 43 fit a cross with one parent missing from the file. About 100 fit no card: they may not have been bred here, or their cross was never carded.
- Another 40 fish with unreadable scales also trace, so their age and brood year come from their parents' card. For 64 more, both are blank.

**This October's samples matter most.** About 45% of the fish our crosses should return this autumn have a parent typed only by Kachemak, with about 80 markers instead of 187. That falls to 7% next year and almost none after. A poor sample has few markers to spare, so please ask for a clean clip from every fish at the rack.

**Fish to re-type, in order:** TC24-244, TC24-142, TC24-179, TC25-051, TC24-232, TC25-186, TC24-017, TC24-022, TC25-072, TC25-014, TC25-195, TC23-110. The reserves are TC25-269, then TC22-057.

**2026 season**
- **Timing:** in December Layla can load the logs and cards, but not the laboratory results. Every season's plates have been run between mid-January and early February. Kasilof should expect a second file when the results are in, probably in late January or soon after. Layla should book the plates with Palouse now.
- **Testing:** I loaded a mock 2026 season and a mock September plate, and the database refused the bad records I tried. These included a male and a female exchanged on a plate, two females exchanged whose ages differed, and two different fish merged as one.
- **Two gaps remain:**
  - Two fish of the same sex exchanged on a plate show only if one traces to parents of the wrong year for its scale age. I estimate that finds about one such exchange in three. For the September plate I will also compare each result with what the fish's earlier well gave, which is possible for eight of the twelve.
  - A male and a female exchanged can be missed when the male's well gives no sex result, about 1 well in 40. Layla must therefore read the sex check before she accepts each plate.

Her steps are in the table `loading_guide`.

**Assumptions:** I used eggs taken to stand for returning fish, with equal survival and our own broodstock's ages at return. I also assumed that archive clips not used in 2024 are still in the freezer.

**Questions for you**
1. Do you agree the twelve fish? Edward needs your answer by August 19 to pull the clips on the 20th.
2. Should one marker be added for the 2019 and 2020 fish? Kachemak has no record of how it was read. Our family data show how, but I left it out because no offspring from those years is still due. Adding it is a one-line change.

Minh

Files are in output/:
- taraa_broodstock.sqlite
- load_register.xlsx
- memo.docx
