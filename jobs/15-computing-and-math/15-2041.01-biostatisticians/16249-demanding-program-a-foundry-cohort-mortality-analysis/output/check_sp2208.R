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
