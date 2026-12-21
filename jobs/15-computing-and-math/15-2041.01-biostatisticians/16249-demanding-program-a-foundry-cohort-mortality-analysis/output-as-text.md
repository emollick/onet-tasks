# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2208\_program\_note.docx

[Open the file](output/2208_program_note.docx) · Word document, 39 KB

Haldane foundry cohort, SP-2208 version 3. Program sp2208_analysis.py; results in 2208_results.xlsx.

#### 1. What moved the 2014 figures

With follow-up to 31 December 2009, the lung cancer SMR for **all workers is now 1.48 (2014 report: 1.88)** and for the **highest silica category 2.45 (2014 report: 2.19)**. The records did not move them. The 2014 method, run on the files now supplied, gives every published figure exactly. All the movement comes from method, and nearly all of it from two changes.

- **Workers not found in the National Death Index (NDI).** The 2014 report treated 669 workers of unknown status as lost and stopped counting them when they were last seen. They had been searched for in the NDI without a match, so they should be taken as alive to the end of 2009. Counting them adds 13,165 person-years and 23.9 expected lung cancer deaths, and no observed ones. All workers: 1.85 to 1.48. Highest category: 2.17 to 1.91.

- **When a worker belongs to a silica category.** The 2014 report put all of a worker’s years in the category he had reached at the end, so years before heavy exposure had built up were counted as heavily exposed. SP-2208 counts each day in the category reached by that day. The highest category keeps its 47 deaths, but 19.1 are expected in place of 24.6: 1.91 to 2.45. The figure for all workers is not affected.

- **Five smaller changes** together take 1.88 to 1.85 and 2.19 to 2.17: lung cancer codes missed in 2014 (ICD-7 163, ICD-10 C33); expected deaths for workers of unrecorded race, whom the 2014 program left without any although the report says they were taken as white; workers with two cards counted once, which removes nine lung cancer deaths counted twice; and the two entry rules in section 2.

The four categories now read 1.16, 0.93, 1.70 and 2.45, from lowest to highest. The 2014 report gave 2.29, 1.28, 1.96 and 2.19, “without a regular gradient”. Step sizes depend on the order of the lines in Table 4. Made alone, the NDI change takes 1.88 to 1.51 and 2.19 to 1.92, and the silica change takes 2.19 to 2.91. Ten more years of follow-up then bring the two SMRs to 1.41 (95% limits 1.22 to 1.62) and 2.32 (1.72 to 3.06). That step is new experience, not method.

#### 2. Rules of entry and exit (SP-2208 section 3)

**Entry** is the latest of three dates.

- **1 January 1960**, the start of the window.

- **The 365th day of employment**, counted over all plants without layoff or leave. A worker who died sooner would never have joined the cohort, so the time before it cannot contain a death.

- **The day the plant’s file becomes complete.** For Ecorse this is 1 July 1971: cards of people who had left or died by then were not handed over, so everyone on file is known to have lived to that day. The 2014 method counted 6,468 Ecorse person-years before it, with 34.2 deaths expected and none observed. Here 726 workers enter on that day. Another 21 enter earlier, because a Livernois or Conant card had already qualified them. The Conant fire (15 August 1958) and the start of the Livernois file (1938) come before 1960 and change nothing.

**Exit** is death or the close of the window, 31 December 2019, for every worker whose death the searches could have found. That includes NDI exceptions M3 and N2, who were searched. **Two groups leave on the date last observed alive**, if that is earlier: the 143 cards the NDI returned unsearched (code R1), and the 276 cards with a last address in Ontario, because the NDI holds US deaths only. The files bear this out. Of 1,860 deaths found by the NDI, Social Security or a state index, none is on these 419 cards; their 14 deaths all came from payroll. In all, 281 workers are lost to follow-up in this way; another 22 in these groups are confirmed alive in 2019 and count to the close.

This rule matters. Carrying the two groups to 2019 would lower the lung cancer SMR from 1.41 to 1.15 by adding people whose deaths we could not see. Ending them at the last day employed instead gives 1.42.

#### 3. Other decisions about the data

- **Second cards.** 128 workers have two cards with the same Social Security key. Each is one worker, with days and silica added over both cards. The 193 cards without a key cannot be linked and stand as separate workers; none looks like someone’s second card.

- **Deaths in 2020.** 19 deaths are dated January to September 2020, although the file codes them dead at the 2019 close and the NDI return says the search ended in 2019. They are counted as alive at the close.

- **Cause of death** is grouped by the ICD revision in force on the date of death. The 53 deaths without a cause count under all causes only.

- **Work histories.** A line that overruns the next is cut at the next line’s start; a blank end date takes the termination date. Layoffs before 1946 were not always recorded, so early days worked and exposure may be somewhat overstated.

- **Estimates.** SMR limits use Byar’s approximation, as in 2014; exact limits for Table 2 are the same to two decimals. In the Poisson model, ages under 40 and the period 1960 to 1964 have no lung cancer deaths and drop out.

#### 4. How the program was checked

- It makes 57 checks of its own on the files, totals and saved workbook, and writes them to the log. All passed. It stops without writing a workbook if one fails; this was tested with a row removed from a file.

- Set to the 2014 method, it reproduces the report: 2,943 workers, 1,358 deaths, 85,324 person-years and every line of Tables 3 and 4.

- A separate R program (check_sp2208.R), written to the same rules but counting by intervals and not by days, agrees with every figure in Tables 1 to 3 and the SP-2208 line of Table 4.

- The 2020 to 2024 update was rehearsed with invented data. Only new files and the settings block were needed.

#### 5. How to run it

Keep the study files in a folder “inputs” beside the folder that holds the program. In the program’s folder type **python3 sp2208_analysis.py**. It takes about two minutes and writes the workbook and the log there. It needs Python 3.10 or later with numpy, pandas, openpyxl and scipy. It only reads the study files.

**For the update**, put the new files in “inputs” and change the settings lines marked \>\>: file names, row counts, the closing date, the vital status column and the NDI years. The rates file must include 2020 to 2024, the vital status file must keep its VS09 column, and the NDI return must be cumulative. If records used in 2014 have since been corrected, set STOP_IF_2014_NOT_REPRODUCED to False. The R check has this run’s dates written in and would need editing.

## 2208\_results.xlsx

[Open the file](output/2208_results.xlsx) · Excel workbook, 10 KB

**Sheet: T1 Cohort**

| Table 1. Cohort and follow-up, 1 January 1960 to 31 December 2019 |   |
|---|---|
| Study 2208, Haldane foundry mortality cohort |   |
|   | Number |
| Personnel records read | 3426 |
| Workers on file | 3298 |
| Excluded: first hired on or after 1 January 1985 | 27 |
| Excluded: less than 365 days employed | 359 |
| In cohort, no person-time in the window | 52 |
| Workers contributing person-time | 2860 |
| Deaths | 1716 |
| of which cause not known | 53 |
| Alive at close | 863 |
| Lost to follow-up | 281 |
| Person-years | 99090 |
| Workers on file: cards with the same Social Security key are one worker (128 second cards). |   |
| Alive at close: 370 confirmed by the pension roll or Social Security, 19 known to have died after the close, and 474 searched in the National Death Index without a match. |   |
| Lost to follow-up: death could not have been found (not searched in the National Death Index, or last address in Canada); person-time ends on the date last observed alive. |   |

**Sheet: T2 SMR by cause**

| Table 2. SMRs by cause of death, 1960 to 2019 |   |   |   |   |   |
|---|---|---|---|---|---|
| US rates |   |   |   |   |   |
| Cause | Observed | Expected | SMR | 95% lower | 95% upper |
| All causes | 1716 | 1771.8 | 0.97 | 0.92 | 1.02 |
| All malignant neoplasms | 467 | 416.5 | 1.12 | 1.02 | 1.23 |
| Trachea, bronchus and lung | 201 | 142.6 | 1.41 | 1.22 | 1.62 |
| Ischaemic heart disease | 321 | 376.5 | 0.85 | 0.76 | 0.95 |
| Non-malignant respiratory disease | 168 | 133.7 | 1.26 | 1.07 | 1.46 |
| Pneumoconioses | 26 | 1.05 | 24.77 | 16.18 | 36.29 |
| Limits by Byar's approximation. Deaths of unknown cause (53) are counted under all causes only, so the cause-specific SMRs are slightly low. |   |   |   |   |   |
| Pneumoconioses are part of non-malignant respiratory disease. |   |   |   |   |   |

**Sheet: T3 Lung by silica**

| Table 3. Lung cancer by cumulative respirable silica, lagged 15 years, 1960 to 2019 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| SMR against US rates; rate ratio from Poisson regression |   |   |   |   |   |   |   |   |   |
| Silica, mg/m³-years | Person-years | Observed | Expected | SMR | 95% lower | 95% upper | Rate ratio | 95% lower | 95% upper |
| Below 0.5 | 49793 | 36 | 32.7 | 1.1 | 0.77 | 1.52 | 1.00 (reference) |   |   |
| 0.5 to below 1.5 | 26098 | 41 | 43.3 | 0.95 | 0.68 | 1.29 | 0.87 | 0.55 | 1.37 |
| 1.5 to below 3.0 | 17226 | 74 | 45.1 | 1.64 | 1.29 | 2.06 | 1.6 | 1.05 | 2.43 |
| 3.0 and above | 5972 | 50 | 21.5 | 2.32 | 1.72 | 3.06 | 2.31 | 1.45 | 3.68 |
| SMR limits by Byar's approximation. Rate ratios are adjusted for sex, race, attained age and calendar period (five-year groups); Wald limits. |   |   |   |   |   |   |   |   |   |
| Exposure is cumulated day by day. A worker moves up a category on the day the lagged total reaches it. |   |   |   |   |   |   |   |   |   |

**Sheet: T4 Change since 2014**

| Table 4. Lung cancer SMR, 2014 report to SP-2208, follow-up to 31 December 2009 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| One line per change in method, applied cumulatively |   |   |   |   |   |   |
| Method | Observed, all | Expected, all | SMR, all | Observed, 3.0 and above | Expected, 3.0 and above | SMR, 3.0 and above |
| Report GLF-R-14-03 | 179 | 95 | 1.88 | 46 | 21 | 2.19 |
| 2014 method re-run on the files now supplied | 179 | 95 | 1.88 | 46 | 21 | 2.19 |
| Lung cancer counted in every ICD revision (adds 163, C33) | 182 | 95 | 1.92 | 47 | 21 | 2.23 |
| Unrecorded race given expected deaths, as white | 182 | 97.5 | 1.87 | 47 | 21.9 | 2.15 |
| Cards of one worker joined, within and across plants | 173 | 94.7 | 1.83 | 47 | 22.1 | 2.12 |
| Person-time from the 365th day worked, not from hire | 173 | 94.7 | 1.83 | 47 | 22.1 | 2.12 |
| Ecorse person-time from 1 July 1971, not before | 173 | 93.3 | 1.85 | 47 | 21.6 | 2.17 |
| NDI search found no match: alive to close, not lost | 173 | 117.2 | 1.48 | 47 | 24.6 | 1.91 |
| Silica category day by day, not the final category | 173 | 117.2 | 1.48 | 47 | 19.1 | 2.45 |
| SP-2208 | 173 | 117.2 | 1.48 | 47 | 19.1 | 2.45 |
| Each line keeps every change above it. The size of a step depends on the order in which the changes are made. |   |   |   |   |   |   |
| NDI line: 669 workers of unknown status were searched in the National Death Index without a match. The 2014 report stopped counting them when they were last seen. Counting them to the close adds 13,165 person-years and 23.9 expected lung cancer deaths; no observed death is added or lost. |   |   |   |   |   |   |
| Silica line: the 2014 report put all of a worker's person-years in the category reached at the end. Counted day by day, the top category keeps its 47 deaths but its person-years fall from 10,784 to 5,299. The figures for all workers are not affected. |   |   |   |   |   |   |
| The SP-2208 line is a separate run of the full method and equals the last change. |   |   |   |   |   |   |

## check\_sp2208.log

[Open the file](output/check_sp2208.log) · log, 1 KB

```
Independent check of 2208_results.xlsx in R version 4.3.3 (2024-02-29) 

Follow-up to 31 December 2019
  AGREE  Table 1                            R: 3426  3298  27  359  52  2860  1716  53  863  281  99090
  AGREE  Table 2 observed                   R: 1716  467  201  321  168  26
  AGREE  Table 2 expected                   R: 1771.80  416.50  142.60  376.50  133.70  1.05
  AGREE  Table 2 SMR                        R: 0.97  1.12  1.41  0.85  1.26  24.77
  AGREE  Table 2 limits                     R: 0.92  1.02  1.22  0.76  1.07  16.18  1.02  1.23  1.62  0.95  1.46  36.29
  AGREE  Table 3 person-years               R: 49793  26098  17226  5972
  AGREE  Table 3 observed                   R: 36  41  74  50
  AGREE  Table 3 expected                   R: 32.7  43.3  45.1  21.5
  AGREE  Table 3 SMR                        R: 1.10  0.95  1.64  2.32
  AGREE  Table 3 limits                     R: 0.77  0.68  1.29  1.72  1.52  1.29  2.06  3.06
  AGREE  Table 3 rate ratios                R: 0.87  1.60  2.31
  AGREE  Table 3 rate-ratio limits          R: 0.55  1.05  1.45  1.37  2.43  3.68

Follow-up to 31 December 2009
  AGREE  Table 4, SP-2208 line              R: 173.00  117.20  1.48  47.00  19.10  2.45

Every item agrees.
```

## check\_sp2208.R

[Open the file](output/check_sp2208.R) · R code, 8 KB

```
# check_sp2208.R   Study 2208: independent check of sp2208_analysis.py
# Written from SP-2208 v3 and the program note, not from the Python code.
# The Python program counts person-time one day at a time. This one cuts each
# worker's follow-up into intervals (birthdays, calendar periods, dates on
# which the lagged exposure crosses a category bound) and adds the intervals.
# Run after the Python program:  Rscript check_sp2208.R > check_sp2208.log
suppressMessages(library(readxl)); options(width = 150)
IN <- "../inputs/"; BOOK <- "2208_results.xlsx"
D  <- function(x) as.Date(x, "%d%b%Y"); Y <- function(d) as.integer(format(d, "%Y"))
rd <- function(f) read.csv(paste0(IN, f), colClasses = "character", na.strings = "")
p <- rd("personnel.csv"); w <- rd("workhist.csv"); v <- rd("vitalstat.csv")
for (k in c("DOB","HIRE","TERM")) p[[k]] <- D(p[[k]])
for (k in c("DOD","DLO")) v[[k]] <- D(v[[k]])
for (k in c("START","END")) w[[k]] <- D(w[[k]])
x   <- as.data.frame(read_excel(paste0(IN, "NDI_return_2021.xlsx"), "Exceptions"))
jem <- as.data.frame(read_excel(paste0(IN, "JEM_silica_rev5.xlsx"), "Silica JEM", skip = 3))
rt  <- as.data.frame(read_excel(paste0(IN, "US_rates_1960_2019.xlsx"), "Rates"))
rt$A <- as.integer(substr(rt$AGEGRP, 1, 2)); rt$P <- as.integer(substr(rt$PERIOD, 1, 4))
rate <- setNames(rt$RATE, paste(rt$CAUSE, rt$SEX, rt$RACE, rt$A, rt$P))

p <- merge(p, v, by = "STUDYID")
p$id  <- ifelse(is.na(p$SSNKEY), p$STUDYID, p$SSNKEY)
p$uns <- p$STUDYID %in% x$STUDYID[x$CODE == "R1"] | p$ADDR_ST == "ON"
w <- merge(w, p[, c("STUDYID","id","PLANT","TERM")], by = "STUDYID")
w$END[is.na(w$END)] <- w$TERM[is.na(w$END)]
add15 <- function(d) { if (!length(d)) return(d); s <- format(d, "%m-%d"); r <- as.Date(paste0(Y(d) + 15, "-", ifelse(s == "02-29", "03-01", s))); r }
bday  <- function(d, a) { s <- format(d, "%m-%d"); y <- Y(d) + a
  leap <- (y %% 4 == 0 & y %% 100 != 0) | y %% 400 == 0
  as.Date(paste0(y, "-", ifelse(s == "02-29" & !leap, "02-28", s))) }

causes <- c("ALL","MN","LUNG","IHD","NMRD","PNEU")
cause_of <- function(code, dod) {                      # groups typed here from the sheet
  if (is.na(code)) return("ALL")
  y <- Y(dod); a <- substr(code, 1, 3); n <- suppressWarnings(as.integer(a)); b <- function(l, h) !is.na(n) && n >= l && n <= h
  g <- if (y < 1968) c(b(140,205), b(162,163), b(420,420), b(470,527), b(523,524))
  else if (y < 1979) c(b(140,209), b(162,162), b(410,414), b(460,519), b(515,516))
  else if (y < 1999) c(b(140,208), b(162,162), b(410,414), b(460,519), b(500,505))
  else { L <- substr(code, 1, 1); k <- as.integer(substr(code, 2, 3))
         c(L == "C" && k <= 97, L == "C" && k %in% 33:34, L == "I" && k %in% 20:25, L == "J", L == "J" && k %in% 60:65) }
  c("ALL", causes[-1][g]) }

PW <- split(p, p$id); WW <- split(w, w$id)
analyse <- function(close) {
  close <- as.Date(close); t1 <- c(late = 0, short = 0, nopt = 0, inn = 0, dead = 0, nocause = 0, lost = 0)
  cells <- list(); deaths <- list()
  for (id in names(PW)) {
    q <- PW[[id]]; h <- WW[[id]]; h <- h[order(h$START), ]
    if (min(q$HIRE) >= as.Date("1985-01-01")) { t1["late"] <- t1["late"] + 1; next }
    n <- nrow(h); if (n > 1) h$END[-n] <- pmin(h$END[-n], h$START[-1] - 1)
    h <- h[!(h$DEPT %in% c("900","910")) & h$END >= h$START, ]
    len <- as.integer(h$END - h$START) + 1L
    if (sum(len) < 365) { t1["short"] <- t1["short"] + 1; next }
    day365 <- function(k) { if (sum(len[k]) < 365) return(as.Date("2999-01-01"))     # date of the 365th day worked
      u <- unlist(lapply(which(k), function(i) seq.int(as.integer(h$START[i]), length.out = len[i])))
      as.Date(sort(u)[365], origin = "1970-01-01") }
    k <- h$PLANT != "E"
    ent <- max(as.Date("1960-01-01"), min(day365(k), max(as.Date("1971-07-01"), day365(rep(TRUE, nrow(h))))))
    dod <- q$DOD[1]
    out <- if (any(q$uns)) min(close, max(c(q$TERM, q$DLO), na.rm = TRUE)) else close
    died <- !is.na(dod) && dod <= out; if (died) out <- dod
    if (out < ent) { t1["nopt"] <- t1["nopt"] + 1; next }
    t1["inn"] <- t1["inn"] + 1; if (died) t1["dead"] <- t1["dead"] + 1
    if (died && is.na(q$UCOD[1])) t1["nocause"] <- t1["nocause"] + 1
    if (!died && out < close) t1["lost"] <- t1["lost"] + 1
    # dates on which cumulative exposure reaches each bound, then 15 years on
    s <- merge(h, jem, by = c("PLANT","DEPT"))
    s$a <- pmax(s$START, as.Date(paste0(s$YR_FROM, "-01-01"))); s$b <- pmin(s$END, as.Date(paste0(s$YR_TO, "-12-31")))
    s <- s[s$b >= s$a, ]; s <- s[order(s$a), ]
    cum <- cumsum(s$MGM3 * (as.integer(s$b - s$a) + 1) / 365.25); before <- c(0, cum)[seq_along(cum)]
    cross <- as.Date(sapply(c(.5, 1.5, 3), function(L) { i <- which(cum >= L - 1e-12)[1]
      if (is.na(i)) return(NA); as.integer(s$a[i]) + ceiling((L - before[i]) * 365.25 / s$MGM3[i] - 1e-9) - 1 }), origin = "1970-01-01")
    cross <- add15(cross[!is.na(cross)])
    ages <- bday(q$DOB[1], seq(20, 85, 5)); per <- as.Date(paste0(seq(1965, 2015, 5), "-01-01"))
    cut <- sort(unique(c(ent, ages, per, cross))); cut <- cut[cut >= ent & cut <= out]
    nd <- as.integer(diff(c(cut, out + 1)))
    A <- 15 + 5 * findInterval(cut, ages); P <- 1960 + 5 * findInterval(cut, per); K <- 1 + findInterval(cut, sort(cross))
    rc <- if (is.na(q$RACE[1])) "W" else q$RACE[1]; m <- length(cut)
    cells[[id]] <- data.frame(sex = q$SEX[1], race = rc, age = A, per = P, cat = K, days = nd)
    if (died) for (g in cause_of(q$UCOD[1], dod)) deaths[[paste(id, g)]] <- data.frame(cause = g, sex = q$SEX[1], race = rc, age = A[m], per = P[m], cat = K[m])
  }
  cl <- do.call(rbind, cells); dt <- do.call(rbind, deaths)
  cl <- aggregate(days ~ sex + race + age + per + cat, cl, sum); cl$py <- cl$days / 365.25
  E <- sapply(causes, function(g) cl$py * rate[paste(g, cl$sex, cl$race, cl$age, cl$per)] / 1e5)
  O <- table(factor(dt$cause, causes)); L <- dt[dt$cause == "LUNG", ]
  cl$y <- as.integer(table(factor(do.call(paste, L[, c("sex","race","age","per","cat")]), do.call(paste, cl[, c("sex","race","age","per","cat")]))))
  list(t1 = t1, py = sum(cl$py), O = c(O), E = colSums(E), PYc = c(tapply(cl$py, cl$cat, sum)),
       Oc = c(tapply(cl$y, cl$cat, sum)), Ec = c(tapply(E[, "LUNG"], cl$cat, sum)), cl = cl)
}
bad <- 0
cmp <- function(what, r, book) { ok <- isTRUE(all.equal(as.numeric(r), as.numeric(book), tolerance = 1e-9)); if (!ok) bad <<- bad + 1
  cat(sprintf("  %-6s %-34s R: %s\n", if (ok) "AGREE" else "DIFFER", what, paste(format(r, trim = TRUE), collapse = "  "))); if (!ok) cat("         workbook:", book, "\n") }
rd2 <- function(x, e = x) ifelse(e < 10, round(x, 2), round(x, 1))
byar <- function(o, e) cbind(o*(1-1/(9*o)-1.96/(3*sqrt(o)))^3/e, (o+1)*(1-1/(9*(o+1))+1.96/(3*sqrt(o+1)))^3/e)
get <- function(sh, rg) { z <- suppressMessages(read_excel(BOOK, sh, range = rg, col_names = FALSE)); as.data.frame(z) }

cat("Independent check of", BOOK, "in", R.version.string, "\n\nFollow-up to 31 December 2019\n")
a <- analyse("2019-12-31"); t <- a$t1
cmp("Table 1", c(nrow(p), length(PW), t["late"], t["short"], t["nopt"], t["inn"], t["dead"], t["nocause"], t["inn"]-t["dead"]-t["lost"], t["lost"], round(a$py)), get(1, "B5:B15")[[1]])
b <- get(2, "B5:F10"); cmp("Table 2 observed", a$O, b[[1]]); cmp("Table 2 expected", rd2(a$E), b[[2]]); cmp("Table 2 SMR", round(a$O/a$E, 2), b[[3]]); cmp("Table 2 limits", c(round(byar(a$O, a$E), 2)), c(b[[4]], b[[5]]))
b <- get(3, "B5:J8"); cmp("Table 3 person-years", round(a$PYc), b[[1]]); cmp("Table 3 observed", a$Oc, b[[2]]); cmp("Table 3 expected", rd2(a$Ec), b[[3]]); cmp("Table 3 SMR", round(a$Oc/a$Ec, 2), b[[4]]); cmp("Table 3 limits", c(round(byar(a$Oc, a$Ec), 2)), c(b[[5]], b[[6]]))
z <- a$cl; for (k in c("age","per")) { o <- tapply(z$y, z[[k]], sum); z <- z[z[[k]] %in% names(o)[o > 0], ] }
g <- glm(y ~ factor(cat) + sex + race + factor(age) + factor(per) + offset(log(py)), poisson, z, control = list(epsilon = 1e-12, maxit = 50))
cf <- summary(g)$coefficients[2:4, 1:2]
cmp("Table 3 rate ratios", round(exp(cf[, 1]), 2), b[2:4, 7]); cmp("Table 3 rate-ratio limits", round(c(exp(cf[,1]-1.959964*cf[,2]), exp(cf[,1]+1.959964*cf[,2])), 2), c(b[2:4, 8], b[2:4, 9]))
cat("\nFollow-up to 31 December 2009\n")
d <- analyse("2009-12-31"); b <- unlist(get(4, "B15:G15"))
cmp("Table 4, SP-2208 line", c(d$O["LUNG"], rd2(d$E["LUNG"]), round(d$O["LUNG"]/d$E["LUNG"], 2), d$Oc[4], rd2(d$Ec[4]), round(d$Oc[4]/d$Ec[4], 2)), b)
cat("\n", if (bad) paste(bad, "item(s) DIFFER") else "Every item agrees.", "\n", sep = "")
quit(status = bad > 0)
```

## sp2208\_analysis.log

[Open the file](output/sp2208_analysis.log) · log, 13 KB

```
sp2208_analysis.py   Study 2208   SP-2208 version 3
Run 12 Dec 2026 20:58:50   Python 3.13.18, numpy 2.5.3, pandas 3.0.5, openpyxl 3.1.5
Window 1960-01-01 to 2019-12-31; Table 4 closes 2009-12-31

----------------------------------------------------------------------------
1. INPUT FILES
----------------------------------------------------------------------------
  personnel.csv                sha256 d1ac242766fa600a
  workhist.csv                 sha256 75c446989cf3c049
  vitalstat.csv                sha256 3a89fa9e1d03c509
  US_rates_1960_2019.xlsx      sha256 0655dd9c0204dd04
  JEM_silica_rev5.xlsx         sha256 15cf7fdfd0bdddf5
  NDI_return_2021.xlsx         sha256 71d0fd60e459503f
  2208_results_layout.xlsx     sha256 c840e7eca336e59a
  PASS  personnel: 3426 rows, as in the file layouts
  PASS  workhist: 13029 rows, as in the file layouts
  PASS  vitalstat: 3426 rows, as in the file layouts
  PASS  every card has one personnel row, one vital-status row and a work history
  PASS  plant, sex and race codes are as laid out
  PASS  every address is a US state or Canadian province
  PASS  birth < hire <= termination on every card
  PASS  plant L: no card ends before 1938-03-01, when its file becomes complete
  PASS  plant C: no card ends before 1958-08-15, when its file becomes complete
  PASS  plant E: no card ends before 1971-07-01, when its file becomes complete
  PASS  only the last line of a card has a blank END
        (291 last lines not closed off: TERM used)
  PASS  every work-history line lies between hire and termination
  PASS  the JEM has one value for every plant, department and year worked
  PASS  rates: one value for every cause, sex, race, age group and period
  PASS  rates cover 1960 to 2019
  Cause groups as read:
        from 1960: ALL all, MN 140-205, LUNG 162-163, IHD 420-420, NMRD 470-527, PNEU 523-524
        from 1968: ALL all, MN 140-209, LUNG 162-162, IHD 410-414, NMRD 460-519, PNEU 515-516
        from 1979: ALL all, MN 140-208, LUNG 162-162, IHD 410-414, NMRD 460-519, PNEU 500-505
        from 1999: ALL all, MN C00-C97, LUNG C33-C34, IHD I20-I25, NMRD J00-J99, PNEU J60-J65
  PASS  VS19: codes A, D, U only, and every death has a date
  PASS  VS09: codes A, D, U only, and every death has a date
  PASS  DOD is present exactly when VS19 = D
  PASS  VS09 = D exactly when death was on or before 2009-12-31
  PASS  every worker not known dead has a date last observed
  PASS  no death or date last observed precedes termination; none is out of order
  PASS  NDI exceptions all match a card
  PASS  NDI return agrees with the files: 3113 sent, 1715 deaths, 183 exceptions
  PASS  no NDI exception was also accepted as a death
  PASS  NDI search runs to the close, 2019-12-31
  PASS  every cause code has the form of the ICD revision in force at death
  PASS  cards sharing a key agree on birth, sex, race, address and vital status
        (193 cards have no key and cannot be linked; 0 of them could be a second card of someone else on birth date, sex, race, dates worked and vital status)
        (race not recorded on 109 cards; 19 deaths are dated after 2019-12-31 and are not counted)

----------------------------------------------------------------------------
2. MAIN ANALYSIS, 1960-01-01 to 2019-12-31
----------------------------------------------------------------------------
  PASS  main: person-days in the table = sum of (exit - entry + 1), 36,192,607
  PASS  main: deaths in the table = deaths by worker, 1716
  PASS  main: silica categories add to the cohort totals for lung cancer
  PASS  main: workers on file = excluded + no person-time + contributing
  PASS  main: contributing = deaths + alive at close + lost
  PASS  main: every death counted lies between entry and close
  PASS  main: lung within cancer, pneumoconiosis within respiratory, groups otherwise exclusive
  PASS  main: no person-time without a reference rate
  PASS  main: no person-time before the 365th day of employment
  Poisson: age 15+ has no lung cancer deaths; its 58 person-years do not enter the model
  Poisson: age 20+ has no lung cancer deaths; its 1,978 person-years do not enter the model
  Poisson: age 25+ has no lung cancer deaths; its 4,989 person-years do not enter the model
  Poisson: age 30+ has no lung cancer deaths; its 7,387 person-years do not enter the model
  Poisson: age 35+ has no lung cancer deaths; its 9,375 person-years do not enter the model
  Poisson: period 1960+ has no lung cancer deaths; its 4,566 person-years do not enter the model
  PASS  Poisson model converged in 8 steps; fitted = observed on every margin
  Poisson: 1250 cells, 25 parameters, 201 deaths, deviance 490.7, Pearson X2 1460.7

  Workers 3298 (cards 3426); hired late 27; under 365 days 359; no person-time 52; contributing 2860
  Deaths 1716, cause unknown 53; alive at close 863; lost 281; person-years 99,090.0
  Cohort members without person-time: died before entry 21, last observed before entry 31
  ALL   O  1716  E  1771.80  SMR  0.97 (0.92 to 1.02)   exact limits 0.92 to 1.02
  MN    O   467  E   416.49  SMR  1.12 (1.02 to 1.23)   exact limits 1.02 to 1.23
  LUNG  O   201  E   142.59  SMR  1.41 (1.22 to 1.62)   exact limits 1.22 to 1.62
  IHD   O   321  E   376.51  SMR  0.85 (0.76 to 0.95)   exact limits 0.76 to 0.95
  NMRD  O   168  E   133.67  SMR  1.26 (1.07 to 1.46)   exact limits 1.07 to 1.46
  PNEU  O    26  E     1.05  SMR 24.77 (16.18 to 36.29)   exact limits 16.18 to 36.29
  silica category 1: PY   49793.4  O    36  E    32.73  SMR  1.10 (0.77 to 1.52)  RR 1.00
  silica category 2: PY   26098.2  O    41  E    43.28  SMR  0.95 (0.68 to 1.29)  RR 0.87 (0.55 to 1.37)
  silica category 3: PY   17226.5  O    74  E    45.06  SMR  1.64 (1.29 to 2.06)  RR 1.60 (1.05 to 2.43)
  silica category 4: PY    5971.9  O    50  E    21.52  SMR  2.32 (1.72 to 3.06)  RR 2.31 (1.45 to 3.68)

----------------------------------------------------------------------------
3. EVIDENCE FOR THE ENTRY AND EXIT RULES
----------------------------------------------------------------------------
  NDI codes ['R1']       cards   143; deaths by source {}
  address in Canada      cards   276; deaths by source {'PAYROLL': 14}
  all other cards        cards  3007; deaths by source {'NDI': 1715, 'PAYROLL': 154, 'SSA': 43, 'STATE': 102}
  Workers entering on 1971-07-01 because that is when Ecorse's file begins: 726
  Ecorse workers admitted earlier on a Livernois or Conant card: 21

----------------------------------------------------------------------------
4. TABLE 4: FROM THE 2014 REPORT TO SP-2208, follow-up to 2009-12-31
----------------------------------------------------------------------------
  PASS  2014 method re-run on the files now supplied: person-days, deaths and expected deaths add to the same totals by worker and by table
        all: O   179  E    95.02  SMR  1.88 (1.62 to 2.18)   top: O    46  E    21.04  SMR  2.19 (1.60 to 2.92)   workers 2943, deaths 1358, PY 85,324
  PASS  Lung cancer counted in every ICD revision (adds 163, C33): person-days, deaths and expected deaths add to the same totals by worker and by table
        all: O   182  E    95.02  SMR  1.92 (1.65 to 2.21)   top: O    47  E    21.04  SMR  2.23 (1.64 to 2.97)   workers 2943, deaths 1358, PY 85,324
  PASS  Unrecorded race given expected deaths, as white: person-days, deaths and expected deaths add to the same totals by worker and by table
        all: O   182  E    97.46  SMR  1.87 (1.61 to 2.16)   top: O    47  E    21.88  SMR  2.15 (1.58 to 2.86)   workers 2943, deaths 1358, PY 85,324
  PASS  Cards of one worker joined, within and across plants: person-days, deaths and expected deaths add to the same totals by worker and by table
        all: O   173  E    94.72  SMR  1.83 (1.56 to 2.12)   top: O    47  E    22.12  SMR  2.12 (1.56 to 2.83)   workers 2855, deaths 1314, PY 83,431
  PASS  Person-time from the 365th day worked, not from hire: person-days, deaths and expected deaths add to the same totals by worker and by table
        all: O   173  E    94.66  SMR  1.83 (1.57 to 2.12)   top: O    47  E    22.12  SMR  2.12 (1.56 to 2.83)   workers 2855, deaths 1314, PY 81,810
  PASS  Ecorse person-time from 1 July 1971, not before: person-days, deaths and expected deaths add to the same totals by worker and by table
        all: O   173  E    93.33  SMR  1.85 (1.59 to 2.15)   top: O    47  E    21.61  SMR  2.17 (1.60 to 2.89)   workers 2855, deaths 1314, PY 75,342
  PASS  NDI search found no match: alive to close, not lost: person-days, deaths and expected deaths add to the same totals by worker and by table
        all: O   173  E   117.22  SMR  1.48 (1.26 to 1.71)   top: O    47  E    24.58  SMR  1.91 (1.40 to 2.54)   workers 2860, deaths 1314, PY 88,507
  PASS  Silica category day by day, not the final category: person-days, deaths and expected deaths add to the same totals by worker and by table
        all: O   173  E   117.22  SMR  1.48 (1.26 to 1.71)   top: O    47  E    19.15  SMR  2.45 (1.80 to 3.26)   workers 2860, deaths 1314, PY 88,507
  PASS  SP-2208 to 2009: person-days in the table = sum of (exit - entry + 1), 32,327,038
  PASS  SP-2208 to 2009: deaths in the table = deaths by worker, 1314
  PASS  SP-2208 to 2009: silica categories add to the cohort totals for lung cancer
  PASS  SP-2208 to 2009: workers on file = excluded + no person-time + contributing
  PASS  SP-2208 to 2009: contributing = deaths + alive at close + lost
  PASS  SP-2208 to 2009: every death counted lies between entry and close
  PASS  SP-2208 to 2009: lung within cancer, pneumoconiosis within respiratory, groups otherwise exclusive
  PASS  SP-2208 to 2009: no person-time without a reference rate
  PASS  SP-2208 to 2009: no person-time before the 365th day of employment
  PASS  the last change gives the full SP-2208 method
        published {'workers': 2943, 'deaths': 1358, 'pyears': 85324, 'obs': 179, 'exp': 95.0, 'smr': 1.88, 'obs4': 46, 'exp4': 21.0, 'smr4': 2.19}
        re-run    {'workers': 2943, 'deaths': 1358, 'pyears': 85324, 'obs': 179, 'exp': 95.0, 'smr': 1.88, 'obs4': 46, 'exp4': 21.0, 'smr4': 2.19}
  PASS  the 2014 method reproduces the published figures

  The re-run by cause and category, for comparison with Tables 3 and 4 of the report:
  ALL   O  1358  E  1112.38  SMR  1.22 (1.16 to 1.29)
  MN    O   392  E   266.01  SMR  1.47 (1.33 to 1.63)
  LUNG  O   179  E    95.02  SMR  1.88 (1.62 to 2.18)
  IHD   O   260  E   264.78  SMR  0.98 (0.87 to 1.11)
  NMRD  O   127  E    72.07  SMR  1.76 (1.47 to 2.10)
  PNEU  O    21  E     0.82  SMR 25.76 (15.94 to 39.38)
  category 1: PY    22521  O    37  E    16.14  SMR  2.29 (1.61 to 3.16)
  category 2: PY    26757  O    33  E    25.76  SMR  1.28 (0.88 to 1.80)
  category 3: PY    24323  O    63  E    32.07  SMR  1.96 (1.51 to 2.51)
  category 4: PY    11722  O    46  E    21.04  SMR  2.19 (1.60 to 2.92)

  SP-2208 to 2009, by category:
  category 1: PY    46250  O    30  E    25.77  SMR  1.16 (0.79 to 1.66)
  category 2: PY    22154  O    32  E    34.58  SMR  0.93 (0.63 to 1.31)
  category 3: PY    14804  O    64  E    37.72  SMR  1.70 (1.31 to 2.17)
  category 4: PY     5299  O    47  E    19.15  SMR  2.45 (1.80 to 3.26)

  Person-time the 2014 method counted in which no death could have been seen:
    first 365 days of employment     PY    1,621  all-cause expected    4.3, observed 0;  lung expected 0.1, observed 0
    Ecorse before its file begins    PY    6,468  all-cause expected   34.2, observed 0;  lung expected 1.3, observed 0

  Exit rule: 669 workers of unknown status at 2009-12-31 were searched without a match (or died later);
    carrying them to the close adds 13,165 person-years and 23.9 expected lung cancer deaths, and no observed deaths.
    Workers still leaving at the date last observed (not searched, or Canada): 281
  Silica: person-years in the top category fall from 10,784 (final category) to 5,299 (day by day)
    SMR by category before: 1.52  1.00  1.57  1.91

… (the rest is in the original file)
```

## sp2208\_analysis.py

[Open the file](output/sp2208_analysis.py) · Python code, 38 KB

```
"""
sp2208_analysis.py
Study 2208, Haldane foundry mortality cohort: analysis to SP-2208 version 3.

Reads the study files as supplied, never writes to them, and produces
    2208_results.xlsx       Tables 1 to 4 in the approved layout
    sp2208_analysis.log     counts, checks, decisions, tables, sensitivity runs
in one run:      python3 sp2208_analysis.py
Needs Python 3.10 or later with numpy, pandas, openpyxl and scipy.

Everything that changes at an update is in the SETTINGS block. The program
stops, without writing the workbook, if any of its checks fails.
"""
import dataclasses, datetime, hashlib, os, platform, re, sys
import numpy as np
import pandas as pd
import openpyxl
from openpyxl.styles import Alignment
from scipy.stats import chi2

# =========================================================================
# SETTINGS.  For the 2020 to 2024 update, change the lines marked >>.
# =========================================================================
INPUT_DIR   = "../inputs"            # relative to this file, or absolute
OUTPUT_DIR  = "."

F_PERSONNEL = "personnel.csv"        # >> new file names, if they change
F_WORKHIST  = "workhist.csv"         # >>
F_VITAL     = "vitalstat.csv"        # >>
F_RATES     = "US_rates_1960_2019.xlsx"   # >> must cover the new close
F_JEM       = "JEM_silica_rev5.xlsx"
F_NDI       = "NDI_return_2021.xlsx" # >> return summary and exceptions, cumulative over all searches
F_LAYOUT    = "2208_results_layout.xlsx"
F_RESULTS   = "2208_results.xlsx"
F_LOG       = "sp2208_analysis.log"

# Row counts promised by file_layouts.txt
EXPECTED_ROWS = dict(personnel=3426, workhist=13029, vitalstat=3426)   # >>

WINDOW_START = "1960-01-01"
CLOSE        = "2019-12-31"          # >> last day of follow-up
VITAL_COL    = "VS19"                # >> vital status at CLOSE
NDI_FROM, NDI_TO = "1979-01-01", "2019-12-31"   # >> years searched in the NDI

HIRED_BEFORE = "1985-01-01"          # SP-2208 section 2
MIN_DAYS     = 365
LAG_YEARS    = 15                    # section 5
CUTS         = [0.5, 1.5, 3.0]       # mg/m3-years, lower bounds of categories 2-4

# First day from which a plant's file holds a card for everyone then on the
# roll or hired later (data management memo, 9 April 2013).
PLANT_OBSERVED_FROM = {"L": "1938-03-01",    # every hourly worker since then
                       "C": "1958-08-15",    # fire destroyed cards of earlier leavers
                       "E": "1971-07-01"}    # earlier leavers' cards not handed over

NOT_SEARCHED_CODES = ["R1"]          # NDI exception codes meaning "not searched"
NOT_WORK = ["900", "910"]            # layoff; sick or military leave

# Table 4: the 2014 report
TABLE4_CLOSE, TABLE4_VITAL_COL = "2009-12-31", "VS09"
PUBLISHED_2014 = dict(workers=2943, deaths=1358, pyears=85324,
                      obs=179, exp=95.0, smr=1.88, obs4=46, exp4=21.0, smr4=2.19)
STOP_IF_2014_NOT_REPRODUCED = True   # >> False only if records used in 2014 were corrected since

RUN_SENSITIVITY = True
# =========================================================================
# END OF SETTINGS
# =========================================================================

HERE = os.path.dirname(os.path.abspath(__file__))
IN   = os.path.join(HERE, INPUT_DIR)
OUT  = os.path.join(HERE, OUTPUT_DIR)
CAUSES = ["ALL", "MN", "LUNG", "IHD", "NMRD", "PNEU"]
CANADA = set("AB BC MB NB NL NS NT NU ON PE QC SK YT".split())
US = set("""AL AK AZ AR CA CO CT DE DC FL GA HI ID IL IN IA KS KY LA ME MD MA MI
MN MS MO MT NE NV NH NJ NM NY NC ND OH OK OR PA RI SC SD TN TX UT VT VA WA WV WI
WY""".split())

_log = open(os.path.join(OUT, F_LOG), "w", encoding="utf-8")
def log(*a):
    s = " ".join(str(x) for x in a)
    print(s); _log.write(s + "\n"); _log.flush()
def head(t): log("\n" + "-" * 76 + "\n" + t + "\n" + "-" * 76)
n_checks = 0
def check(ok, text):
    """Write the check to the log; stop the run if it fails."""
    global n_checks
    n_checks += 1
    log(("  PASS  " if ok else "  FAIL  ") + text)
    if not ok:
        log("\n*** RUN STOPPED: a check failed. No workbook has been written. ***")
        _log.close(); sys.exit(1)
def ts(x): return pd.Timestamp(x)
EPOCH = np.datetime64("1900-01-01")
def daynum(s): return ((s - ts("1900-01-01")).dt.days).astype("float64")   # NaN = blank
def dn(x): return (ts(x) - ts("1900-01-01")).days
def show(d): return str(EPOCH + np.timedelta64(int(d), "D"))


# ---- 1. read -------------------------------------------------------------
def path(f): return os.path.join(IN, f)
def read_csv(f, dates):
    d = pd.read_csv(path(f), dtype=str, keep_default_na=False)
    d = d.apply(lambda c: c.str.strip())
    for c in dates:
        d[c] = daynum(pd.to_datetime(d[c].where(d[c] != ""), format="%d%b%Y"))
    return d

def read_all():
    head("1. INPUT FILES")
    for f in (F_PERSONNEL, F_WORKHIST, F_VITAL, F_RATES, F_JEM, F_NDI, F_LAYOUT):
        log(f"  {f:28s} sha256 {hashlib.sha256(open(path(f),'rb').read()).hexdigest()[:16]}")
    p = read_csv(F_PERSONNEL, ["DOB", "HIRE", "TERM"])
    w = read_csv(F_WORKHIST, ["START", "END"])
    v = read_csv(F_VITAL, ["DOD", "DLO"])
    for name, d in (("personnel", p), ("workhist", w), ("vitalstat", v)):
        check(len(d) == EXPECTED_ROWS[name], f"{name}: {len(d)} rows, as in the file layouts")
    check(p.STUDYID.is_unique and v.STUDYID.is_unique
          and set(p.STUDYID) == set(v.STUDYID) == set(w.STUDYID),
          "every card has one personnel row, one vital-status row and a work history")
    check(p.PLANT.isin(list(PLANT_OBSERVED_FROM)).all() and p.SEX.isin(["M", "F"]).all()
          and p.RACE.isin(["W", "N", ""]).all(), "plant, sex and race codes are as laid out")
    check(p.ADDR_ST.isin(CANADA | US).all(), "every address is a US state or Canadian province")
    check(p[["DOB", "HIRE", "TERM"]].notna().all().all()
          and ((p.DOB < p.HIRE) & (p.HIRE <= p.TERM)).all(), "birth < hire <= termination on every card")
    for pl, d in PLANT_OBSERVED_FROM.items():
        check((p[p.PLANT == pl].TERM >= dn(d)).all(),
              f"plant {pl}: no card ends before {d}, when its file becomes complete")

    # work history
    w["SEQ"] = w.SEQ.astype(int)
    w = w.merge(p[["STUDYID", "PLANT", "HIRE", "TERM"]], on="STUDYID").sort_values(["STUDYID", "SEQ"])
    last = ~w.STUDYID.duplicated(keep="last")
    check(w.END.notna()[~last].all(), "only the last line of a card has a blank END")
    log(f"        ({w.END.isna().sum()} last lines not closed off: TERM used)")
    w["END"] = w.END.fillna(w.TERM)
    check(((w.START >= w.HIRE) & (w.END <= w.TERM) & (w.START <= w.END)).all(),
          "every work-history line lies between hire and termination")

    # job-exposure matrix -> one value per plant, department and year
    j = pd.read_excel(path(F_JEM), sheet_name="Silica JEM", header=None, dtype=str)
    r0 = j.index[j[0] == "PLANT"][0]
    j.columns = j.loc[r0]; j = j.loc[r0 + 1:].dropna(how="all")
    jem = {}
    for r in j.itertuples():
        for y in range(int(r.YR_FROM), int(r.YR_TO) + 1):
            k = (r.PLANT, r.DEPT, y)
            if k in jem: check(False, f"JEM has two values for {k}")
            jem[k] = float(r.MGM3)
    yr = lambda d: (EPOCH + d.astype(int).to_numpy().astype("timedelta64[D]")).astype("datetime64[Y]").astype(int) + 1970
    y1, y2 = yr(w.START), yr(w.END)
    miss = [1 for pl, dp, a, b in zip(w.PLANT, w.DEPT, y1, y2) if dp not in NOT_WORK
            for y in range(a, b + 1) if (pl, dp, y) not in jem]
    check(not miss, "the JEM has one value for every plant, department and year worked")

    # rates -> array [cause, sex, race, age group, period]
    r = pd.read_excel(path(F_RATES), sheet_name="Rates", dtype={"AGEGRP": str, "PERIOD": str})
    ages = sorted(r.AGEGRP.unique(), key=lambda s: int(re.match(r"\d+", s)[0]))
    pers = sorted(r.PERIOD.unique())
    check(sorted(r.CAUSE.unique()) == sorted(CAUSES)
          and len(r) == len(CAUSES) * 4 * len(ages) * len(pers)
          and not r.duplicated(["CAUSE", "SEX", "RACE", "AGEGRP", "PERIOD"]).any()
          and (r.RATE >= 0).all(), "rates: one value for every cause, sex, race, age group and period")
    R = np.full((len(CAUSES), 2, 3, len(ages), len(pers)), 0.0)       # race index 2 = blank, no rate
    R[r.CAUSE.map(CAUSES.index), r.SEX.map("MF".index), r.RACE.map("WN".index),
      r.AGEGRP.map(ages.index), r.PERIOD.map(pers.index)] = r.RATE
    agelo = [int(re.match(r"\d+", a)[0]) for a in ages]
    perlo = [int(x[:4]) for x in pers]; perhi = int(pers[-1][-4:])
    check(perlo[0] <= ts(WINDOW_START).year and perhi >= ts(CLOSE).year, f"rates cover {perlo[0]} to {perhi}")

    # cause groups, read from the sheet so the definitions are not retyped
    g = pd.read_excel(path(F_RATES), sheet_name="Cause groups", dtype=str)
    revs = []                                   # (first year, {cause: (low, high)})
    for c in g.columns[2:]:
        first = int(re.search(r"\((\d{4})", c)[1])
        d = {}
        for cause, t in zip(g.CAUSE, g[c]):
            d[cause] = None if t.strip() == "all" else tuple((t.strip().split("-") * 2)[:2])
        revs.append((first, d))
    log("  Cause groups as read:")
    for first, d in revs:
        log(f"        from {first}: " + ", ".join(f"{k} {'all' if x is None else '-'.join(x)}" for k, x in d.items()))

    # vital status and the NDI return
    dead = v.DOD.notna()
    for col in {VITAL_COL, TABLE4_VITAL_COL}:
        check(v[col].isin(["A", "D", "U"]).all() and (dead | (v[col] != "D")).all(),
              f"{col}: codes A, D, U only, and every death has a date")
    check(((v[VITAL_COL] == "D") == dead).all(), f"DOD is present exactly when {VITAL_COL} = D")
    t = ((v[TABLE4_VITAL_COL] == "D") == (v.DOD <= dn(TABLE4_CLOSE)))
    check(t.all(), f"{TABLE4_VITAL_COL} = D exactly when death was on or before {TABLE4_CLOSE}")
    check(v[~dead].DLO.notna().all(), "every worker not known dead has a date last observed")
    m = p.merge(v, on="STUDYID")
    check(not ((m.DOD < m.TERM) | (m.DLO < m.TERM) | (m.DLO > m.DOD)).any(),
          "no death or date last observed precedes termination; none is out of order")
    x = pd.read_excel(path(F_NDI), sheet_name="Exceptions", dtype=str)
    check(x.STUDYID.is_unique and set(x.STUDYID) <= set(p.STUDYID), "NDI exceptions all match a card")
    s = pd.read_excel(path(F_NDI), sheet_name="Return summary", header=None)
    s = dict(zip(s[0], s[1]))
    nsent = (~(dead & v.SOURCE.isin(["PAYROLL", "SSA", "STATE"]))).sum()
    check(nsent == int(s["Records sent, number"]) and (v.SOURCE == "NDI").sum() == int(s["Deaths accepted"])
          and len(x) == int(s["Exceptions listed"]),
          f"NDI return agrees with the files: {nsent} sent, {(v.SOURCE=='NDI').sum()} deaths, {len(x)} exceptions")
    m = m.merge(x.rename(columns={"CODE": "NDICODE"}), on="STUDYID", how="left").fillna({"NDICODE": ""})
    check(not ((m.NDICODE != "") & (m.SOURCE == "NDI")).any(), "no NDI exception was also accepted as a death")
    check(ts(NDI_FROM) <= ts(NDI_TO) and ts(NDI_TO) >= ts(CLOSE), f"NDI search runs to the close, {CLOSE}")

    # codes must belong to the revision in force at death (ICD-10 = letter first)
    d = m[(m.UCOD != "") & (m.DOD >= dn(WINDOW_START))]
    icd10 = d.UCOD.str.match(r"[A-Z]\d\d") & ~((d.UCOD.str.match(r"E\d{3}")) & (d.DOD < dn("1999-01-01")))
    check((icd10 == (d.DOD >= dn("1999-01-01"))).all(), "every cause code has the form of the ICD revision in force at death")

    # the same key must mean the same person
    k = m[m.SSNKEY != ""].groupby("SSNKEY")[["DOB", "SEX", "RACE", "ADDR_ST", "DOD", "UCOD", "DLO",
                                           VITAL_COL, TABLE4_VITAL_COL]].nunique(dropna=False)
    check((k == 1).all().all(), "cards sharing a key agree on birth, sex, race, address and vital status")
    b = m[m.SSNKEY == ""]
    j2 = b.merge(m, on=["DOB", "SEX", "RACE"], suffixes=("", "_2"))
    j2 = j2[(j2.STUDYID != j2.STUDYID_2) & ((j2.HIRE > j2.TERM_2) | (j2.HIRE_2 > j2.TERM))]
    samefate = (j2.DOD == j2.DOD_2) | (j2.DOD.isna() & j2.DOD_2.isna() & (j2.DLO == j2.DLO_2))
    log(f"        ({len(b)} cards have no key and cannot be linked; {int(samefate.sum())} of them could be"
        " a second card of someone else on birth date, sex, race, dates worked and vital status)")
    log(f"        (race not recorded on {(p.RACE=='').sum()} cards; {int((m.DOD > dn(CLOSE)).sum())} deaths are"
        f" dated after {CLOSE} and are not counted)")
    return m, w, jem, R, agelo, perlo, revs


# ---- 2. method switches ---------------------------------------------------
@dataclasses.dataclass(frozen=True)
class Method:
    """All True = SP-2208. All False = mort14.sas, the program of the 2014 report."""
    icd_by_revision:   bool = True   # cause groups in all four ICD revisions
    blank_race_white:  bool = True   # expected deaths for workers of unrecorded race
    link_cards:        bool = True   # one worker = all cards with the same key
    enter_at_mindays:  bool = True   # person-time from the 365th day, not from hire
    plant_start:       bool = True   # no person-time before the plant's file is complete
    searched_to_close: bool = True   # searched in NDI, no match: alive to the close
    exposure_by_day:   bool = True   # category on each day, not the final category
    unsearched_exit:   str  = "DLO"  # sensitivity runs only: DLO, TERM or CLOSE
SP2208 = Method()
M2014  = Method(False, False, False, False, False, False, False)


# ---- 3. cohort ------------------------------------------------------------
def segments(m, w, linked):
    """Employment spells. A later line closes off an earlier one; leave is dropped."""
    s = w.merge(m[["STUDYID", "WID_L" if linked else "WID_C"]]
                .rename(columns={"WID_L": "WID", "WID_C": "WID"}), on="STUDYID")
    s = s.sort_values(["WID", "START", "STUDYID", "SEQ"])
    nxt = s.groupby("WID").START.shift(-1)
    s["END"] = np.fmin(s.END, nxt - 1)
    return s[(~s.DEPT.isin(NOT_WORK)) & (s.END >= s.START)]

def date_reached(st, en, n):
    """Day on which the n-th day of employment is completed; inf if never."""
    c = np.cumsum(en - st + 1)
    i = np.searchsorted(c, n)
    return np.inf if i == len(c) else en[i] - (c[i] - n)

def cohort(m, w, meth, close):
    """One row per worker with dates of entry and exit. Returns (workers, spells)."""
    vs = VITAL_COL if close == dn(CLOSE) else TABLE4_VITAL_COL
    seg = segments(m, w, meth.link_cards)
    m = m.assign(WID=m.WID_L if meth.link_cards else m.WID_C,
                 UNS=m.NDICODE.isin(NOT_SEARCHED_CODES) | m.ADDR_ST.isin(CANADA))
    c = m.sort_values(["WID", "HIRE"]).groupby("WID").agg(
        SEX=("SEX", "first"), RACE=("RACE", "first"), DOB=("DOB", "first"), HIRE=("HIRE", "min"),
        TERM=("TERM", "max"), DOD=("DOD", "first"), UCOD=("UCOD", "first"), SOURCE=("SOURCE", "first"),
        DLO=("DLO", "max"), VS=(vs, "first"), UNS=("UNS", "any"), CARDS=("STUDYID", "size"))
    c["DAYS"] = (seg.END - seg.START + 1).groupby(seg.WID).sum().reindex(c.index).fillna(0)
    c["LATE"]  = c.HIRE >= dn(HIRED_BEFORE)
    c["SHORT"] = ~c.LATE & (c.DAYS < MIN_DAYS)
    c["COHORT"] = ~c.LATE & ~c.SHORT
    seg = seg[seg.WID.isin(c.index[c.COHORT])]

    # entry
    obs = {k: dn(d) for k, d in PLANT_OBSERVED_FROM.items()} if meth.plant_start else {k: -1 for k in PLANT_OBSERVED_FROM}
    need = MIN_DAYS if meth.enter_at_mindays else 1
    entry = {}
    for wid, g in seg.groupby("WID"):
        st, en, pl = g.START.to_numpy(), g.END.to_numpy(), g.PLANT.map(obs).to_numpy()
        # membership can be seen only from cards that had survived by that date
        entry[wid] = min(max(T, date_reached(st[pl <= T], en[pl <= T], need)) for T in np.unique(pl))
    e = pd.Series(entry, dtype=float).reindex(c.index)
    c["ENTRY"] = np.maximum(e, dn(WINDOW_START))

    # exit
    known_to = {"DLO": np.fmax(c.DLO, c.TERM), "TERM": c.TERM,
                "CLOSE": pd.Series(float(close), c.index)}[meth.unsearched_exit]
    if meth.searched_to_close:
        last = known_to.where(c.UNS, close).clip(upper=close)
    else:                                         # 2014: unknown status leaves at DLO
        last = c.DLO.where(c.VS == "U", close).clip(upper=close)
    c["DIED"] = c.DOD.notna() & (c.DOD <= last)
    c["EXIT"] = c.DOD.where(c.DIED, last)
    c["IN"] = c.COHORT & (c.EXIT >= c.ENTRY)
    c["LOST"] = c.IN & ~c.DIED & (c.EXIT < close)
    return c, seg


# ---- 4. cause of death ----------------------------------------------------
def cause_flags(c, revs, by_rev):
    """Array [worker, cause]; blank code counts in ALL only."""
    c3 = c.UCOD.str[:3]; out = np.zeros((len(c), len(CAUSES)), bool); out[:, 0] = True
    num = c3.str.fullmatch(r"\d{3}")
    if by_rev:
        start = [dn(f"{f}-01-01") for f, _ in revs]
        for i, (f, d) in enumerate(revs):
            lo = start[i] if i else -1
            hi = start[i + 1] if i + 1 < len(revs) else np.inf
            inrev = (c.DOD >= lo) & (c.DOD < hi)
            for k, cause in enumerate(CAUSES):
                if d[cause] is not None:
                    a, b = d[cause]
                    ok = num if a[0].isdigit() else ~num & (c3 != "")
                    out[:, k] |= (inrev & ok & (c3 >= a) & (c3 <= b)).to_numpy()
    else:                                        # mort14.sas step 3: ICD-9 and ICD-10 codes only
        C, J = c3.str[:1] == "C", c3.str[:1] == "J"
        rng = lambda a, b: (c3 >= a) & (c3 <= b)
        out[:, 1] = rng("140", "208") | C
        out[:, 2] = c3.isin(["162", "C34"])
        out[:, 3] = rng("410", "414") | rng("I20", "I25")
        out[:, 4] = rng("460", "519") | J
        out[:, 5] = rng("500", "505") | rng("J60", "J65")
    return out & c.DIED.to_numpy()[:, None]


# ---- 5. person-days, observed and expected --------------------------------
class Calendar:
    """Look-up by day number (days since 1 Jan 1900)."""
    def __init__(s, perlo):
        s.n = dn(f"{ts(CLOSE).year + 1}-12-31") + 1
        d = EPOCH + np.arange(s.n).astype("timedelta64[D]")
        s.year = d.astype("datetime64[Y]").astype(int) + 1970
        doy = (d - d.astype("datetime64[M]")).astype(int)               # day of month - 1
        mon = d.astype("datetime64[M]").astype(int)
        back = (mon - 12 * LAG_YEARS).astype("datetime64[M]")
        length = ((back + np.timedelta64(1, "M")).astype("datetime64[D]") - back.astype("datetime64[D]")).astype(int)
        s.lag = (back.astype("datetime64[D]") - EPOCH).astype(int) + np.minimum(doy, length - 1)
        s.per = np.clip(np.searchsorted(perlo, s.year, "right") - 1, 0, None)

def birthdays(dob, ages):
    b = pd.Timestamp("1900-01-01") + pd.Timedelta(days=int(dob))
    return np.array([(b + pd.DateOffset(years=a) - ts("1900-01-01")).days for a in ages])

def run(D, meth, close):
    m, w, jem, R, agelo, perlo, revs = D
    c, seg = cohort(m, w, meth, dn(close))
    cal = Calendar(perlo); nA, nP, nC = len(agelo), len(perlo), len(CUTS) + 1
    a = c[c.IN].copy()
    flags = cause_flags(a, revs, meth.icd_by_revision)
    if meth.blank_race_white: race = a.RACE.replace("", "W")
    else:                     race = a.RACE
    sx, rc = a.SEX.map("MF".index).to_numpy(), race.map({"W": 0, "N": 1, "": 2}).to_numpy()
    days = np.zeros((2, 3, nA, nP, nC))                                  # person-days
    obs  = np.zeros((len(CAUSES), 2, 3, nA, nP, nC))
    groups = {k: g for k, g in seg.groupby("WID")}
    for i, (wid, r) in enumerate(a.iterrows()):
        g = groups[wid]; d0, d1 = int(g.START.min()), int(g.END.max())
        # cumulative exposure at the end of each day from first to last day worked
        dose = np.zeros(d1 - d0 + 1)
        for pl, dp, s, e in zip(g.PLANT, g.DEPT, g.START.astype(int), g.END.astype(int)):
            ys = cal.year[s:e + 1]; val = np.array([jem[pl, dp, y] for y in range(ys[0], ys[-1] + 1)])
            dose[s - d0:e + 1 - d0] = val[ys - ys[0]]
        cum = np.concatenate([[0.0], np.cumsum(dose) / 365.25])
        t = np.arange(int(r.ENTRY), int(r.EXIT) + 1)
        lagged = cum[np.clip(cal.lag[t] - d0 + 1, 0, len(cum) - 1)]
        if not meth.exposure_by_day: lagged = np.full(len(t), lagged[-1])
        cat = np.searchsorted(CUTS, lagged, "right")
        age = np.clip(np.searchsorted(birthdays(r.DOB, agelo), t, "right") - 1, 0, None)
        cell = (age * nP + cal.per[t]) * nC + cat
        days[sx[i], rc[i]] += np.bincount(cell, minlength=nA * nP * nC).reshape(nA, nP, nC)
        if r.DIED: obs[:, sx[i], rc[i], age[-1], cal.per[t[-1]], cat[-1]] += flags[i]
    py = days / 365.25
    ex = py[None] * R[..., None] / 1e5
    return dict(c=c, a=a, flags=flags, py=py, obs=obs, exp=ex, close=close, meth=meth,
                O=obs.sum((1, 2, 3, 4, 5)), E=ex.sum((1, 2, 3, 4, 5)),
                Oc=obs[2].sum((0, 1, 2, 3)), Ec=ex[2].sum((0, 1, 2, 3)), PYc=py.sum((0, 1, 2, 3)))


# ---- 6. estimates ---------------------------------------------------------
def byar(o, e):
    """95 percent limits for observed/expected by Byar's approximation, as in 2014."""
    lo = 0.0 if o == 0 else o * (1 - 1 / (9 * o) - 1.96 / (3 * o ** .5)) ** 3 / e
    return lo, (o + 1) * (1 - 1 / (9 * (o + 1)) + 1.96 / (3 * (o + 1) ** .5)) ** 3 / e
def exact(o, e):
    return (0.0 if o == 0 else chi2.ppf(.025, 2 * o) / 2 / e), chi2.ppf(.975, 2 * o + 2) / 2 / e

def poisson(res, agelo=None, perlo=None, quiet=False):
    """Rate ratios by silica category, adjusted for sex, race, age and period."""
    py, ob = res["py"], res["obs"][2]
    ix = np.argwhere(py > 0); y = ob[tuple(ix.T)]; n = py[tuple(ix.T)]
    names = ["sex", "race", "age", "period"]
    # a level without a lung cancer death has rate zero and carries no information
    keep = np.ones(len(y), bool)
    for k in range(4):
        for lv in np.unique(ix[:, k]):
            if y[ix[:, k] == lv].sum() == 0:
                keep &= ix[:, k] != lv
                if not quiet: log(f"  Poisson: {names[k]} {[None, None, agelo, perlo][k][lv] if k > 1 else lv}+ has no lung cancer deaths; its"
                                  f" {n[ix[:, k] == lv].sum():,.0f} person-years do not enter the model")
    ix, y, n = ix[keep], y[keep], n[keep]
    X = [np.ones(len(y))]
    for k in (4, 0, 1, 2, 3):                                   # category first, lowest = reference
        for lv in np.unique(ix[:, k])[1:]: X.append((ix[:, k] == lv).astype(float))
    X = np.column_stack(X); b = np.zeros(X.shape[1]); b[0] = np.log(y.sum() / n.sum())
    for it in range(50):
        mu = n * np.exp(X @ b); I = X.T @ (mu[:, None] * X)
        step = np.linalg.solve(I, X.T @ (y - mu)); b += step
        if abs(step).max() < 1e-10: break
    mu = n * np.exp(X @ b); V = np.linalg.inv(X.T @ (mu[:, None] * X)); se = np.sqrt(np.diag(V))
    if not quiet:
        check(abs(step).max() < 1e-10 and abs(X.T @ (y - mu)).max() < 1e-6, f"Poisson model converged in {it+1} steps; fitted = observed on every margin")
        log(f"  Poisson: {len(y)} cells, {X.shape[1]} parameters, {y.sum():.0f} deaths, deviance "
            f"{2*np.sum(np.where(y>0, y*np.log(np.where(y>0,y,1)/mu),0)-(y-mu)):.1f}, Pearson X2 {np.sum((y-mu)**2/mu):.1f}")
    q = 1.959964
    return [(np.exp(b[k]), np.exp(b[k] - q * se[k]), np.exp(b[k] + q * se[k])) for k in range(1, len(CUTS) + 1)]


# ---- 7. totals that must agree ---------------------------------------------
def check_run(res, name, full=False):
    c, a = res["c"], res["a"]
    pd_direct = (a.EXIT - a.ENTRY + 1).sum()
    ok = (abs(res["py"].sum() * 365.25 - pd_direct) < .5 and res["O"][0] == a.DIED.sum()
          and res["Oc"].sum() == res["O"][2] and np.isclose(res["Ec"].sum(), res["E"][2])
          and (res["flags"].sum(0) == res["O"]).all())
    if not full:
        check(ok, f"{name}: person-days, deaths and expected deaths add to the same totals by worker and by table")
        return
    check(abs(res["py"].sum() * 365.25 - pd_direct) < .5, f"{name}: person-days in the table = sum of (exit - entry + 1), {pd_direct:,.0f}")
    check(res["O"][0] == a.DIED.sum(), f"{name}: deaths in the table = deaths by worker, {a.DIED.sum()}")
    check(ok, f"{name}: silica categories add to the cohort totals for lung cancer")
    check(len(c) == c.LATE.sum() + c.SHORT.sum() + (c.COHORT & ~c.IN).sum() + len(a), f"{name}: workers on file = excluded + no person-time + contributing")
    alive = (~a.DIED & ~a.LOST).sum()
    check(len(a) == a.DIED.sum() + alive + a.LOST.sum(), f"{name}: contributing = deaths + alive at close + lost")
    check(not (a.DIED & ((a.DOD < a.ENTRY) | (a.DOD > dn(res["close"])))).any(), f"{name}: every death counted lies between entry and close")
    f = res["flags"]
    check((f[:, 2] <= f[:, 1]).all() and (f[:, 5] <= f[:, 4]).all() and (f[:, 1:2].sum(1) + f[:, 3] + f[:, 4] <= 1).all(),
          f"{name}: lung within cancer, pneumoconiosis within respiratory, groups otherwise exclusive")
    check(res["py"][:, 2].sum() == 0, f"{name}: no person-time without a reference rate")
    check((a.ENTRY - a.HIRE + 1 >= MIN_DAYS).all(), f"{name}: no person-time before the {MIN_DAYS}th day of employment")


# ---- 8. workbook ------------------------------------------------------------
def r_exp(e): return (round(e, 2), "0.00") if e < 10 else (round(e, 1), "#,##0.0")
def put(ws, cell, val, fmt=None, center=False):
    c = ws[cell]; c.value = val
    if fmt: c.number_format = fmt
    if center: c.alignment = Alignment(horizontal="right")
def footnotes(ws, row, lines, lastcol):
    for t in lines:
        ws.merge_cells(f"A{row}:{lastcol}{row}"); c = ws[f"A{row}"]; c.value = t
        c.alignment = Alignment(wrap_text=True, vertical="top")
        width = sum(ws.column_dimensions[chr(k)].width for k in range(65, ord(lastcol) + 1))
        ws.row_dimensions[row].height = 15 * (1 + int(len(t) / (width * 1.12)))
        row += 1

def write_workbook(m, main, rr, t4, notes4):
    wb = openpyxl.load_workbook(path(F_LAYOUT))
    y0, y1 = ts(WINDOW_START).year, ts(CLOSE).year
    long = lambda d: f"{ts(d).day} {ts(d):%B %Y}"
    c, a = main["c"], main["a"]
    ws = wb["T1 Cohort"]; ws["A1"] = f"Table 1. Cohort and follow-up, {long(WINDOW_START)} to {long(CLOSE)}"
    alive = ~a.DIED & ~a.LOST
    vals = [len(m), len(c), c.LATE.sum(), c.SHORT.sum(), (c.COHORT & ~c.IN).sum(), len(a), a.DIED.sum(),
            (a.DIED & (a.UCOD == "")).sum(), alive.sum(), a.LOST.sum(), round(main["py"].sum())]
    for i, x in enumerate(vals): put(ws, f"B{5+i}", int(x), "#,##0")
    conf, late = (a.VS == "A") & alive, alive & a.DOD.notna()
    footnotes(ws, 17, [
        f"Workers on file: cards with the same Social Security key are one worker ({len(m)-len(c)} second cards).",
        f"Alive at close: {conf.sum():,} confirmed by the pension roll or Social Security, {late.sum()} known to have died after the "
        f"close, and {(alive & ~conf & ~late).sum():,} searched in the National Death Index without a match.",
        "Lost to follow-up: death could not have been found (not searched in the National Death Index, or last address in Canada); "
        "person-time ends on the date last observed alive."], "B")
    ws = wb["T2 SMR by cause"]; ws["A1"] = f"Table 2. SMRs by cause of death, {y0} to {y1}"
    for i in range(len(CAUSES)):
        o, e = main["O"][i], main["E"][i]; lo, hi = byar(o, e); ev, ef = r_exp(e)
        for col, v, f in zip("BCDEF", (int(o), ev, round(o/e, 2), round(lo, 2), round(hi, 2)), ("#,##0", ef, "0.00", "0.00", "0.00")):
            put(ws, f"{col}{5+i}", v, f)
    footnotes(ws, 12, [f"Limits by Byar's approximation. Deaths of unknown cause ({vals[7]}) are counted under all causes only, so the "
                       "cause-specific SMRs are slightly low.", "Pneumoconioses are part of non-malignant respiratory disease."], "F")
    ws = wb["T3 Lung by silica"]; ws["A1"] = f"Table 3. Lung cancer by cumulative respirable silica, lagged {LAG_YEARS} years, {y0} to {y1}"
    for i in range(len(CUTS) + 1):
        o, e = main["Oc"][i], main["Ec"][i]; lo, hi = byar(o, e); ev, ef = r_exp(e)
        for col, v, f in zip("BCDEFG", (round(main["PYc"][i]), int(o), ev, round(o/e, 2), round(lo, 2), round(hi, 2)),
                             ("#,##0", "#,##0", ef, "0.00", "0.00", "0.00")): put(ws, f"{col}{5+i}", v, f)
        if i:
            for col, v in zip("HIJ", rr[i-1]): put(ws, f"{col}{5+i}", round(v, 2), "0.00")
    ws["H5"].alignment = Alignment(horizontal="right")
    footnotes(ws, 10, ["SMR limits by Byar's approximation. Rate ratios are adjusted for sex, race, attained age and calendar period (five-year groups); Wald limits.",
                       "Exposure is cumulated day by day. A worker moves up a category on the day the lagged total reaches it."], "J")
    ws = wb["T4 Change since 2014"]
    ws["A1"] = f"Table 4. Lung cancer SMR, 2014 report to SP-2208, follow-up to {long(TABLE4_CLOSE)}"
    rows = t4[:-1]; assert len(rows) <= 9
    for i, (label, o, e, o4, e4) in list(enumerate(rows)) + [(9, t4[-1])]:
        r = 6 + i
        if i < 9: put(ws, f"A{r}", label)
        for col, v, f in zip("BCDEFG", (int(o), *r_exp(e)[:1], round(o/e, 2), int(o4), *r_exp(e4)[:1], round(o4/e4, 2)),
                             ("#,##0", r_exp(e)[1], "0.00", "#,##0", r_exp(e4)[1], "0.00")): put(ws, f"{col}{r}", v, f)
    for r in range(5, 16):
        for col in "ABCDEFG": ws[f"{col}{r}"].alignment = Alignment(vertical="center", horizontal="left" if col == "A" else "right")
        ws.row_dimensions[r].height = 18
    for col, f in zip("CDFG", ("0.0", "0.00", "0.0", "0.00")): ws[f"{col}5"].number_format = f
    footnotes(ws, 17, [
        "Each line keeps every change above it. The size of a step depends on the order in which the changes are made.",
        *notes4,
        "The SP-2208 line is a separate run of the full method and equals the last change."], "G")
    wb.save(os.path.join(OUT, F_RESULTS))


# ---- 9. main ----------------------------------------------------------------
def fmt(o, e): lo, hi = byar(o, e); return f"O {o:5.0f}  E {e:8.2f}  SMR {o/e:5.2f} ({lo:.2f} to {hi:.2f})"

def main():
    log("sp2208_analysis.py   Study 2208   SP-2208 version 3")
    log(f"Run {datetime.datetime.now():%d %b %Y %H:%M:%S}   Python {platform.python_version()}, numpy {np.__version__}, pandas {pd.__version__}, openpyxl {openpyxl.__version__}")
    log(f"Window {WINDOW_START} to {CLOSE}; Table 4 closes {TABLE4_CLOSE}")
    D = read_all(); m = D[0]
    m["WID_C"] = m.STUDYID
    m["WID_L"] = m.STUDYID.where(m.SSNKEY == "", m.SSNKEY)
    D = (m,) + D[1:]

    head(f"2. MAIN ANALYSIS, {WINDOW_START} to {CLOSE}")
    res = run(D, SP2208, CLOSE); c, a = res["c"], res["a"]
    check_run(res, "main", full=True)
    rr = poisson(res, D[4], D[5])
    log(f"\n  Workers {len(c)} (cards {len(m)}); hired late {c.LATE.sum()}; under {MIN_DAYS} days {c.SHORT.sum()}; "
        f"no person-time {(c.COHORT & ~c.IN).sum()}; contributing {len(a)}")
    log(f"  Deaths {a.DIED.sum()}, cause unknown {(a.DIED & (a.UCOD=='')).sum()}; alive at close {(~a.DIED & ~a.LOST).sum()}; "
        f"lost {a.LOST.sum()}; person-years {res['py'].sum():,.1f}")
    log("  Cohort members without person-time: " + ", ".join(f"{k} {v}" for k, v in {
        "died before entry": (c.COHORT & ~c.IN & c.DIED).sum(), "last observed before entry": (c.COHORT & ~c.IN & ~c.DIED).sum()}.items()))
    for i, k in enumerate(CAUSES): log(f"  {k:5s} {fmt(res['O'][i], res['E'][i])}   exact limits {exact(res['O'][i], res['E'][i])[0]:.2f} to {exact(res['O'][i], res['E'][i])[1]:.2f}")
    for i in range(len(CUTS) + 1):
        log(f"  silica category {i+1}: PY {res['PYc'][i]:9.1f}  {fmt(res['Oc'][i], res['Ec'][i])}"
            + (f"  RR {rr[i-1][0]:.2f} ({rr[i-1][1]:.2f} to {rr[i-1][2]:.2f})" if i else "  RR 1.00"))

    head("3. EVIDENCE FOR THE ENTRY AND EXIT RULES")
    un = m.NDICODE.isin(NOT_SEARCHED_CODES) | m.ADDR_ST.isin(CANADA)
    for nm, q in ((f"NDI codes {NOT_SEARCHED_CODES}", m.NDICODE.isin(NOT_SEARCHED_CODES)), ("address in Canada", m.ADDR_ST.isin(CANADA)), ("all other cards", ~un)):
        log(f"  {nm:22s} cards {q.sum():5d}; deaths by source " + str(m[q & m.DOD.notna()].SOURCE.value_counts().sort_index().to_dict()))
    two = m.groupby("WID_L").PLANT.agg(set)
    e71 = c[c.COHORT & (c.ENTRY == dn(PLANT_OBSERVED_FROM["E"]))]
    log(f"  Workers entering on {PLANT_OBSERVED_FROM['E']} because that is when Ecorse's file begins: {len(e71)}")
    log(f"  Ecorse workers admitted earlier on a Livernois or Conant card: "
        f"{sum('E' in two[k] for k in c.index[c.IN & (c.ENTRY < dn(PLANT_OBSERVED_FROM['E']))])}")

    head(f"4. TABLE 4: FROM THE 2014 REPORT TO SP-2208, follow-up to {TABLE4_CLOSE}")
    steps = [("2014 method re-run on the files now supplied", {}),
             ("Lung cancer counted in every ICD revision (adds 163, C33)", dict(icd_by_revision=True)),
             ("Unrecorded race given expected deaths, as white", dict(blank_race_white=True)),
             ("Cards of one worker joined, within and across plants", dict(link_cards=True)),
             ("Person-time from the 365th day worked, not from hire", dict(enter_at_mindays=True)),
             ("Ecorse person-time from 1 July 1971, not before", dict(plant_start=True)),
             ("NDI search found no match: alive to close, not lost", dict(searched_to_close=True)),
             ("Silica category day by day, not the final category", dict(exposure_by_day=True))]
    meth, t4, runs = M2014, [], []
    for label, ch in steps:
        meth = dataclasses.replace(meth, **ch); r = run(D, meth, TABLE4_CLOSE); runs.append(r)
        check_run(r, label)
        t4.append((label, r["O"][2], r["E"][2], r["Oc"][-1], r["Ec"][-1]))
        log(f"        all: {fmt(r['O'][2], r['E'][2])}   top: {fmt(r['Oc'][-1], r['Ec'][-1])}   workers {len(r['a'])}, deaths {r['a'].DIED.sum()}, PY {r['py'].sum():,.0f}")
    f = run(D, SP2208, TABLE4_CLOSE); check_run(f, "SP-2208 to 2009", full=True)
    t4.append(("SP-2208", f["O"][2], f["E"][2], f["Oc"][-1], f["Ec"][-1]))
    check(t4[-1][1:] == t4[-2][1:], "the last change gives the full SP-2208 method")
    r, P = runs[0], PUBLISHED_2014
    got = dict(workers=len(r["a"]), deaths=int(r["a"].DIED.sum()), pyears=round(r["py"].sum()), obs=int(r["O"][2]), exp=float(round(r["E"][2], 1)),
               smr=float(round(r["O"][2] / r["E"][2], 2)), obs4=int(r["Oc"][-1]), exp4=float(round(r["Ec"][-1], 1)), smr4=float(round(r["Oc"][-1] / r["Ec"][-1], 2)))
    log(f"        published {P}\n        re-run    {got}")
    if STOP_IF_2014_NOT_REPRODUCED: check(got == P, "the 2014 method reproduces the published figures")
    else: log("  NOTE  2014 figures " + ("reproduced" if got == P else "NOT reproduced; first line of Table 4 shows the effect of changed records"))
    log("\n  The re-run by cause and category, for comparison with Tables 3 and 4 of the report:")
    for i, k in enumerate(CAUSES): log(f"  {k:5s} {fmt(r['O'][i], r['E'][i])}")
    for i in range(len(CUTS) + 1): log(f"  category {i+1}: PY {r['PYc'][i]:8.0f}  {fmt(r['Oc'][i], r['Ec'][i])}")
    log("\n  SP-2208 to 2009, by category:")
    for i in range(len(CUTS) + 1): log(f"  category {i+1}: PY {f['PYc'][i]:8.0f}  {fmt(f['Oc'][i], f['Ec'][i])}")
    log("\n  Person-time the 2014 method counted in which no death could have been seen:")
    log_blind(D, runs)

    x, y = runs[5]["c"], runs[6]["c"]; mv = y.IN & (y.EXIT > x.EXIT)
    ad = runs[6]["py"].sum() - runs[5]["py"].sum()
    log(f"\n  Exit rule: {mv.sum()} workers of unknown status at {TABLE4_CLOSE} were searched without a match (or died later);"
        f"\n    carrying them to the close adds {ad:,.0f} person-years and {runs[6]['E'][2]-runs[5]['E'][2]:.1f} expected lung cancer deaths, and no observed deaths."
        f"\n    Workers still leaving at the date last observed (not searched, or Canada): {runs[6]['a'].LOST.sum()}")
    notes4 = [
        f"NDI line: {mv.sum()} workers of unknown status were searched in the National Death Index without a match. The 2014 report stopped counting them "
        f"when they were last seen. Counting them to the close adds {ad:,.0f} person-years and {runs[6]['E'][2]-runs[5]['E'][2]:.1f} expected lung cancer deaths; no observed death is added or lost.",
        f"Silica line: the 2014 report put all of a worker's person-years in the category reached at the end. Counted day by day, the top category keeps its "
        f"{runs[7]['Oc'][-1]:.0f} deaths but its person-years fall from {runs[6]['PYc'][-1]:,.0f} to {runs[7]['PYc'][-1]:,.0f}. The figures for all workers are not affected."]
    log(f"  Silica: person-years in the top category fall from {runs[6]['PYc'][-1]:,.0f} (final category) to {runs[7]['PYc'][-1]:,.0f} (day by day)")
    for k, n in ((6, "before"), (7, "after")):
        log(f"    SMR by category {n}: " + "  ".join(f"{o/e:.2f}" for o, e in zip(runs[k]["Oc"], runs[k]["Ec"])))
    log("\n  Each change made alone to the 2014 method (order does not matter here):")
    for label, ch in steps[1:]:
        q = run(D, dataclasses.replace(M2014, **ch), TABLE4_CLOSE)
        log(f"    {label:60s} all {q['O'][2]/q['E'][2]:.2f}   top {q['Oc'][-1]/q['Ec'][-1]:.2f}")

    if RUN_SENSITIVITY:
        head("5. SENSITIVITY OF THE MAIN RESULTS (not in the tables)")
        for nm, mt in (("as specified", SP2208),
                       ("not searched / Canada: leave at last day employed", dataclasses.replace(SP2208, unsearched_exit="TERM")),
                       ("not searched / Canada: carried to the close", dataclasses.replace(SP2208, unsearched_exit="CLOSE")),
                       ("Ecorse counted from hire as in 2014", dataclasses.replace(SP2208, plant_start=False))):
            q = run(D, mt, CLOSE); z = poisson(q, quiet=True)
            log(f"  {nm:50s} all causes {q['O'][0]/q['E'][0]:.3f}  lung {q['O'][2]/q['E'][2]:.3f}  top category {q['Oc'][-1]/q['Ec'][-1]:.3f}  RR top {z[-1][0]:.2f}  PY {q['py'].sum():,.0f}")

    write_workbook(m, res, rr, t4, notes4)
    head("6. END")
    back = openpyxl.load_workbook(os.path.join(OUT, F_RESULTS))
    check(back["T2 SMR by cause"]["B7"].value == int(res["O"][2]) and back["T4 Change since 2014"]["D15"].value == round(f["O"][2] / f["E"][2], 2)
          and back["T1 Cohort"]["B15"].value == round(res["py"].sum()), "the saved workbook holds the figures in this log")
    log(f"\n  All {n_checks} checks passed. Written: {F_RESULTS}, {F_LOG}")
    _log.close()


def log_blind(D, runs):
    """All-cause and lung cancer expectation in the stretches that steps 4 and 5 remove."""
    for nm, i, j in (("first 365 days of employment", 4, 3), ("Ecorse before its file begins", 5, 4)):
        x, y = runs[j], runs[i]
        log(f"    {nm:32s} PY {x['py'].sum()-y['py'].sum():8,.0f}  all-cause expected {x['E'][0]-y['E'][0]:6.1f}, observed {x['O'][0]-y['O'][0]:.0f};"
            f"  lung expected {x['E'][2]-y['E'][2]:.1f}, observed {x['O'][2]-y['O'][2]:.0f}")


if __name__ == "__main__":
    main()
```
