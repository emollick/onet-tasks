# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## note.docx

[Open the file](output/note.docx) · Word document, 39 KB

For Malia Abebe. August 2026.

The site is done and ready for Bryan: 250 titles, each with its own page, and dates for all 28 districts. Three requests are not on it the way they were asked: Reggie's overdue list, Jamal's logins and Jessica's banner. Here is what you can tell each person.

#### What each person asked for

| **Request**                                           | **What I did and why**                                                                                                                                                                                                                                                                        |
|-------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Reggie: keep the overdue page**                     | **No.** It puts teachers' names and what they borrowed on the open web. The handbook says we call the teacher, then the principal. The old address now goes to "If something is late". His Friday list can still do its job if it goes privately to principals.                               |
| **Reggie: drop the K numbers**                        | **Off the pages, but still working underneath.** The lid codes are built on them. Phones scanned lids about 2,000 times in April and May, and 168 of the 934 searches were K numbers. Every lid on a kit we still lend opens that kit's contents list. Typing a K number still finds the kit. |
| **Jamal: post the new logins**                        | **No.** Anyone could read them. The streaming page says who has the service (his 23 districts) and to email us from a school address, as the handbook says.                                                                                                                                   |
| **Jessica: workshops in a sliding banner at the top** | **On the home page, but lower down and not sliding.** All six are on their own page with a sign-up link. The hit count was not teachers: 2,928 of the 2,999 hits were the automatic check that the server is up. People made 71. They opened the van page 640 times.                          |
| **Vincent: welcome first, in full, with a photo**     | **In full on "Who we are".** The home page has two lines of it and a link. Teachers with four minutes need the search box first. His photo can go in when he has it.                                                                                                                          |
| **Clyde: changed days, real dates**                   | **Yes.** The five changed districts are on the home page, the van page and their own pages. Every stop is a date, and so is every order and due date.                                                                                                                                         |
| **Anna: test kits findable, not orderable**           | **Yes.** All nine come up by name, marked "For examiners only", with an email link to Anna and no order button.                                                                                                                                                                               |
| **Bryan: host rules, redirects, fresh exports**       | **Yes.** The site follows his rules. The redirect list is 592 rows of his 600. It covers the lids, the old pages and every kit link that people followed from outside the old search in April and May. I added refresh_kit.zip, which rebuilds the site from a new export.                    |

#### To settle before the 17th

1.  **Take the old overdue and streaming pages down now.** They show nine teachers' names and last year's passwords, and they stay up until the 17th unless Bryan pulls them. (You, Bryan)

2.  **Decide who answers login requests,** and whether Jamal should email the new logins to the 23 districts' offices before then. That would head off most of his calls. (You, Jamal)

3.  **Close the nine assessment kits in the booking system.** The site no longer links to their order pages, but an old bookmark may still open one. I could not check that from here. (Anna, Bryan)

4.  **Three lids nobody can match: K-0067, K-0301 and K-0427.** Each was scanned three times this spring and got an error. They are not in the export. For now they open a page that says to call us. (Reggie)

5.  **Check the holiday van runs.** By the handbook, the Labor Day route runs Friday, September 11, and the Veterans Day route runs Friday, November 13. No van goes out October 22, November 25 or November 26. (Clyde)

6.  **Are you all right with longer loans?** The handbook says most are four weeks. With this fall's holidays only 62 of 143 deliveries are. Many run six to eight. Turkey Red and Stone Post reach ten: what arrives September 30 is due December 9. I followed the second-stop rule as written. (You)

7.  **Number Talks, Day 2.** I have the date, October 29, but no time. (Jessica)

8.  **Colors.** The brand sheet's gold headlines and gray text are too pale on white to read easily on a phone. I used the dark blue for words and kept gold for buttons and trim. (You)

9.  **One more export, about Friday the 14th,** so copy counts are current on launch day. They are from August 3 now. Bryan should also point his server check at the new workshops page or the home page. (Bryan)

#### Good to know

**Thursday the 13th.** Unzip the whole file first (on Windows, right-click and Extract All), then open index.html in the folder. Search, van dates and every page work without wifi. Order buttons go to the booking system, so those will not open in the 4-H building.

**The old search** came up empty for 484 of 934 searches. I ran all 934 through the new one. 892 find titles. The other 42 were for things we do not have, and it says so and, where it can, offers the closest thing: breakout boxes (16), Cricut (12), green screen (7), ukuleles (4) and the parachute (3), which has been withdrawn. That could be a shopping list.

**Twelve titles are left out** because we have no copy to lend. Nine are withdrawn. Three are missing: Frindle, Integer Walk and Drone Flight School.

## redirects.csv

[Open the file](output/redirects.csv) · CSV table, 25 KB

| old\_address | new\_address |
|---|---|
| /default.asp | /index.html |
| /van.asp | /van-days.html |
| /search.asp | /catalogue.html |
| /borrow.asp | /borrowing.html |
| /streaming.asp | /streaming.html |
| /workshops.asp | /workshops.html |
| /staff.asp | /about.html#people |
| /welcome.asp | /about.html#welcome |
| /overdue.asp | /borrowing.html#overdue |
| /list.asp?cat=SCI | /catalogue.html?area=SCI |
| /list.asp?cat=MATH | /catalogue.html?area=MATH |
| /list.asp?cat=SS | /catalogue.html?area=SS |
| /list.asp?cat=ELA | /catalogue.html?area=ELA |
| /list.asp?cat=TECH | /catalogue.html?area=TECH |
| /list.asp?cat=ARTS | /catalogue.html?area=ARTS |
| /list.asp?cat=HPE | /catalogue.html?area=HPE |
| /list.asp?cat=SPED | /catalogue.html?area=SPED |
| /list.asp?cat=PD | /catalogue.html?area=PD |
| /docs/handbook2024.pdf | /borrowing.html |
| /docs/van2025-26.pdf | /van-days.html |
| /kit.asp?k=0067 | /box-help.html |
| /kit.asp?k=0301&amp;src=lid | /box-help.html |
| /kit.asp?k=0427&amp;src=lid | /box-help.html |
| /kit.asp?k=0001 | /titles/200007.html#box |
| /kit.asp?k=0002 | /titles/200018.html#box |
| /kit.asp?k=0003 | /titles/200045.html#box |
| /kit.asp?k=0004 | /titles/200067.html#box |
| /kit.asp?k=0006 | /titles/200085.html#box |
| /kit.asp?k=0007 | /titles/200085.html#box |
| /kit.asp?k=0008 | /titles/200102.html#box |
| /kit.asp?k=0009 | /titles/200102.html#box |
| /kit.asp?k=0010 | /titles/200125.html#box |
| /kit.asp?k=0011 | /titles/200148.html#box |
| /kit.asp?k=0012 | /titles/200148.html#box |
| /kit.asp?k=0013 | /titles/200175.html#box |
| /kit.asp?k=0014 | /titles/200175.html#box |
| /kit.asp?k=0015 | /titles/200183.html#box |
| /kit.asp?k=0016 | /titles/200183.html#box |
| /kit.asp?k=0017 | /titles/200202.html#box |
| /kit.asp?k=0018 | /titles/200202.html#box |
| /kit.asp?k=0019 | /titles/200202.html#box |
| /kit.asp?k=0020 | /titles/200210.html#box |
| /kit.asp?k=0021 | /titles/200210.html#box |
| /kit.asp?k=0022 | /titles/200210.html#box |
| /kit.asp?k=0023 | /titles/200228.html#box |
| /kit.asp?k=0024 | /titles/200228.html#box |
| /kit.asp?k=0025 | /titles/200237.html#box |
| /kit.asp?k=0026 | /titles/200242.html#box |
| /kit.asp?k=0027 | /titles/200242.html#box |
| /kit.asp?k=0028 | /titles/200265.html#box |
| /kit.asp?k=0029 | /titles/200265.html#box |
| /kit.asp?k=0030 | /titles/200265.html#box |
| /kit.asp?k=0031 | /titles/200045.html#box |
| /kit.asp?k=0033 | /titles/200270.html#box |
| /kit.asp?k=0034 | /titles/200277.html#box |
| /kit.asp?k=0035 | /titles/200288.html#box |
| /kit.asp?k=0036 | /titles/200288.html#box |
| /kit.asp?k=0037 | /titles/200018.html#box |
| /kit.asp?k=0038 | /titles/200295.html#box |

… (533 more rows in the original file)

## refresh\_kit.zip

[Open the file](output/refresh_kit.zip) · ZIP archive, 95 KB

```
refresh_kit/how_to_refresh.txt  (2,254 bytes)
refresh_kit/web/images/prairie.svg  (75,481 bytes)
refresh_kit/web/images/icon.png  (9,192 bytes)
refresh_kit/web/images/prairie-forks-logo.png  (39,643 bytes)
refresh_kit/web/assets/start.js  (43 bytes)
refresh_kit/web/assets/site.css  (13,880 bytes)
refresh_kit/web/assets/search.js  (9,555 bytes)
refresh_kit/web/assets/site.js  (11,520 bytes)
refresh_kit/settings/search_words.csv  (3,018 bytes)
refresh_kit/settings/van_stops.csv  (833 bytes)
refresh_kit/settings/extra_redirects.csv  (1,311 bytes)
refresh_kit/settings/picks.csv  (236 bytes)
refresh_kit/settings/topic_words.csv  (5,715 bytes)
refresh_kit/settings/district_calendars.csv  (2,363 bytes)
refresh_kit/settings/workshops.csv  (535 bytes)
refresh_kit/settings/linked_old_numbers.csv  (375 bytes)
refresh_kit/settings/title_wording.csv  (194 bytes)
refresh_kit/settings/title_notes.csv  (630 bytes)
refresh_kit/settings/van_run_days.csv  (177 bytes)
refresh_kit/settings/closed_days.csv  (226 bytes)
refresh_kit/settings/last_year_days.csv  (420 bytes)
refresh_kit/settings/not_held.csv  (547 bytes)
refresh_kit/build.py  (52,532 bytes)
```

## site.zip

[Open the file](output/site.zip) · ZIP archive, 864 KB

```
about.html  (5,450 bytes)
borrowing.html  (8,022 bytes)
box-help.html  (2,610 bytes)
catalogue.html  (142,356 bytes)
index.html  (16,002 bytes)
streaming.html  (13,674 bytes)
van-days.html  (12,180 bytes)
workshops.html  (5,687 bytes)
assets/catalogue-data.js  (99,521 bytes)
assets/search.js  (9,555 bytes)
assets/site.css  (13,880 bytes)
assets/site.js  (11,520 bytes)
assets/start.js  (43 bytes)
assets/van-data.js  (9,172 bytes)
images/icon.png  (9,192 bytes)
images/prairie-forks-logo.png  (39,643 bytes)
images/prairie.svg  (75,481 bytes)
titles/200007.html  (8,550 bytes)
titles/200018.html  (8,629 bytes)
titles/200045.html  (8,828 bytes)
titles/200067.html  (8,365 bytes)
titles/200075.html  (8,392 bytes)
titles/200085.html  (8,206 bytes)
titles/200102.html  (8,575 bytes)
titles/200125.html  (8,704 bytes)
titles/200148.html  (8,084 bytes)
titles/200175.html  (8,158 bytes)
titles/200183.html  (8,646 bytes)
titles/200202.html  (8,738 bytes)
titles/200210.html  (8,378 bytes)
titles/200228.html  (8,340 bytes)
titles/200237.html  (8,094 bytes)
titles/200242.html  (8,720 bytes)
titles/200265.html  (8,577 bytes)
titles/200270.html  (8,734 bytes)
titles/200277.html  (8,329 bytes)
titles/200288.html  (8,349 bytes)
titles/200295.html  (8,192 bytes)
titles/200319.html  (8,516 bytes)
titles/200342.html  (8,638 bytes)
titles/200368.html  (7,863 bytes)
titles/200395.html  (8,439 bytes)
titles/200401.html  (8,550 bytes)
titles/200435.html  (8,125 bytes)
titles/200447.html  (8,581 bytes)
titles/200471.html  (8,620 bytes)
titles/200490.html  (8,203 bytes)
titles/200500.html  (8,312 bytes)
titles/200529.html  (8,914 bytes)
titles/200533.html  (8,398 bytes)
titles/200573.html  (8,804 bytes)
titles/200581.html  (8,504 bytes)
titles/200608.html  (8,249 bytes)
titles/200637.html  (8,248 bytes)
titles/200660.html  (8,274 bytes)
titles/200673.html  (8,576 bytes)
titles/200695.html  (8,494 bytes)
titles/200718.html  (8,243 bytes)
titles/200735.html  (8,881 bytes)
titles/200763.html  (8,698 bytes)
titles/200775.html  (7,764 bytes)
titles/200802.html  (8,596 bytes)
titles/200830.html  (8,353 bytes)
titles/200856.html  (8,205 bytes)
titles/200878.html  (8,206 bytes)
titles/200894.html  (7,788 bytes)
titles/200898.html  (7,804 bytes)
titles/200904.html  (8,429 bytes)
titles/200920.html  (8,517 bytes)
titles/200939.html  (8,614 bytes)
titles/200949.html  (8,422 bytes)
titles/200973.html  (8,068 bytes)
titles/201001.html  (8,944 bytes)
titles/201025.html  (7,822 bytes)
titles/201072.html  (7,845 bytes)
titles/201098.html  (8,404 bytes)
titles/201144.html  (8,308 bytes)
titles/201155.html  (8,281 bytes)
titles/201182.html  (8,410 bytes)
titles/201185.html  (8,073 bytes)
titles/201206.html  (8,655 bytes)
titles/201227.html  (8,350 bytes)
titles/201230.html  (8,620 bytes)
titles/201250.html  (8,383 bytes)
titles/201264.html  (8,271 bytes)
titles/201267.html  (8,326 bytes)
titles/201295.html  (8,471 bytes)
titles/201320.html  (8,376 bytes)
titles/201333.html  (8,345 bytes)
titles/201359.html  (8,019 bytes)
titles/201378.html  (7,969 bytes)
titles/201391.html  (8,345 bytes)
titles/201400.html  (6,552 bytes)
titles/201422.html  (8,074 bytes)
titles/201450.html  (8,548 bytes)
titles/201459.html  (8,475 bytes)
titles/201485.html  (8,416 bytes)
titles/201498.html  (8,299 bytes)
titles/201503.html  (8,301 bytes)
titles/201517.html  (8,261 bytes)
titles/201541.html  (8,339 bytes)
titles/201551.html  (6,578 bytes)
titles/201560.html  (8,155 bytes)
titles/201588.html  (8,215 bytes)
titles/201592.html  (8,590 bytes)
titles/201620.html  (8,268 bytes)
titles/201647.html  (8,879 bytes)
titles/201654.html  (8,382 bytes)
titles/201683.html  (8,441 bytes)
titles/201704.html  (8,596 bytes)
titles/201732.html  (8,500 bytes)
titles/201741.html  (8,285 bytes)
titles/201785.html  (8,643 bytes)
titles/201812.html  (8,463 bytes)
titles/201863.html  (7,853 bytes)
titles/201874.html  (8,501 bytes)
titles/201903.html  (6,550 bytes)
titles/201916.html  (6,689 bytes)
titles/201925.html  (8,324 bytes)
titles/201939.html  (8,200 bytes)
titles/201960.html  (8,387 bytes)
titles/201968.html  (8,055 bytes)
titles/201983.html  (8,404 bytes)
titles/202002.html  (7,801 bytes)
titles/202029.html  (8,701 bytes)
titles/202051.html  (6,466 bytes)
titles/202056.html  (8,730 bytes)
titles/202068.html  (8,437 bytes)
titles/202085.html  (6,431 bytes)
titles/202103.html  (8,598 bytes)
titles/202122.html  (8,360 bytes)
titles/202151.html  (8,537 bytes)
titles/202177.html  (8,247 bytes)
titles/202191.html  (8,518 bytes)
titles/202206.html  (8,369 bytes)
titles/202232.html  (7,790 bytes)
titles/202264.html  (7,886 bytes)
titles/202278.html  (8,260 bytes)
titles/202297.html  (8,111 bytes)
titles/202303.html  (8,046 bytes)
titles/202328.html  (8,542 bytes)
titles/202345.html  (8,315 bytes)
titles/202368.html  (8,706 bytes)
titles/202393.html  (7,835 bytes)
titles/202409.html  (6,461 bytes)
titles/202428.html  (8,145 bytes)
titles/202431.html  (8,305 bytes)
titles/202453.html  (8,295 bytes)
titles/202473.html  (8,244 bytes)
titles/202502.html  (8,251 bytes)
titles/202527.html  (8,411 bytes)
titles/202532.html  (8,256 bytes)
titles/202552.html  (8,151 bytes)
titles/202567.html  (8,565 bytes)
titles/202587.html  (8,765 bytes)
titles/202591.html  (8,626 bytes)
titles/202597.html  (7,739 bytes)
titles/202620.html  (8,938 bytes)
titles/202643.html  (8,674 bytes)
titles/202655.html  (8,642 bytes)
titles/202660.html  (8,681 bytes)
titles/202683.html  (8,809 bytes)
titles/202690.html  (8,379 bytes)
titles/202695.html  (8,874 bytes)
titles/202706.html  (8,190 bytes)
titles/202715.html  (8,666 bytes)
titles/202738.html  (8,186 bytes)
titles/202761.html  (8,357 bytes)
titles/202770.html  (8,316 bytes)
titles/202779.html  (8,727 bytes)
titles/202795.html  (8,641 bytes)
titles/202844.html  (8,744 bytes)
titles/202862.html  (8,429 bytes)
titles/202879.html  (8,654 bytes)
titles/202885.html  (8,255 bytes)
titles/202896.html  (8,476 bytes)
titles/202917.html  (8,802 bytes)
titles/202923.html  (8,652 bytes)
titles/202934.html  (8,452 bytes)
titles/202944.html  (8,438 bytes)
titles/202951.html  (6,467 bytes)
titles/202961.html  (8,282 bytes)
titles/202991.html  (8,330 bytes)
titles/203009.html  (8,201 bytes)
titles/203018.html  (8,521 bytes)
titles/203038.html  (8,304 bytes)
titles/203053.html  (8,262 bytes)
titles/203060.html  (8,155 bytes)
titles/203080.html  (8,747 bytes)
titles/203087.html  (8,352 bytes)
titles/203112.html  (8,551 bytes)
titles/203118.html  (8,771 bytes)
titles/203143.html  (8,221 bytes)
titles/203164.html  (8,146 bytes)
titles/203190.html  (8,518 bytes)
titles/203199.html  (8,664 bytes)
titles/203220.html  (8,312 bytes)
titles/203245.html  (8,222 bytes)
titles/203256.html  (8,756 bytes)
titles/203261.html  (8,796 bytes)
titles/203276.html  (7,900 bytes)
titles/203290.html  (8,386 bytes)
titles/203317.html  (8,046 bytes)
titles/203320.html  (8,805 bytes)
titles/203345.html  (8,294 bytes)
titles/203389.html  (7,989 bytes)
titles/203398.html  (8,253 bytes)
titles/203422.html  (8,620 bytes)
titles/203451.html  (8,465 bytes)
titles/203465.html  (8,614 bytes)
titles/203492.html  (8,709 bytes)
titles/203497.html  (6,545 bytes)
titles/203500.html  (8,501 bytes)
titles/203523.html  (8,816 bytes)
titles/203528.html  (8,486 bytes)
titles/203551.html  (8,407 bytes)
titles/203555.html  (8,411 bytes)
titles/203576.html  (8,689 bytes)
titles/203592.html  (8,575 bytes)
titles/203601.html  (7,776 bytes)
titles/203629.html  (7,597 bytes)
titles/203646.html  (7,882 bytes)
titles/203660.html  (8,202 bytes)
titles/203681.html  (8,419 bytes)
titles/203704.html  (8,360 bytes)
titles/203714.html  (8,441 bytes)
titles/203725.html  (7,760 bytes)
titles/203745.html  (8,408 bytes)
titles/203753.html  (8,391 bytes)
titles/203781.html  (8,796 bytes)
titles/203810.html  (8,652 bytes)
titles/203828.html  (7,458 bytes)
titles/203853.html  (8,337 bytes)
titles/203874.html  (7,834 bytes)
titles/203889.html  (7,547 bytes)
titles/203913.html  (8,629 bytes)

… (the rest is in the original file)
```
