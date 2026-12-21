# What the team of AIs handed in, as text

[Back](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SJC-25-041R1\_analysis.R

[Open the file](output/SJC-25-041R1_analysis.R) · R code, 43 KB

```
# =============================================================================
# SJC-25-041 (revised).  Analysis script.
#
# WHAT IT DOES   Produces every number in the revised manuscript and in the
#                response to reviewers, and draws Figure 1.
# HOW TO RUN     Rscript SJC-25-041R1_analysis.R  <folder holding the data files>
#                The folder defaults to the working directory. Figure 1 is saved
#                in the working directory as figure1.png.
# NEEDS          R 4.x and one add-on package, readxl (for the application log).
# DATA           releases.csv, returns_arrests.csv, misconducts.csv,
#                course_records.csv, Application_log_F13-S20.xlsx, exactly as
#                delivered. Nothing is edited by hand before or in this script.
#                Person-level files cannot be shared (Agreement 2024-117, s. 3.2).
# SMALL NUMBERS  The same agreement (s. 5) bars release of any count of persons
#                from 1 to 10, or of figures from which one can be worked out.
#                cnt() stops with an error if such a count is sent to the output.
#                Where the manuscript withholds a figure, this script withholds
#                it too and says so.
# OUTPUT         Each line gives where the number is used, what it is, and the
#                value. Lines marked "Check only" are not quoted in the manuscript
#                or the response. The output to expect is at the foot of this
#                file, for checking without the data.
# RANDOM SEED    Set once, below. Used for the permutation test and the multiple
#                imputation only.
# =============================================================================

args <- commandArgs(trailingOnly = TRUE)
dir  <- if (length(args)) args[1] else "."
if (!requireNamespace("readxl", quietly = TRUE)) stop("Please install.packages('readxl')")
set.seed(25041)
f_ <- function(x) file.path(dir, x)

# ---- helpers ----------------------------------------------------------------
say <- function(where, what, value) cat(sprintf("%-14s | %-66s | %s\n", where, what, value))
hdr <- function(x) cat("\n== ", x, "\n", sep = "")
cnt <- function(n) {                       # disclosure check on every count
  if (any(n >= 1 & n <= 10)) stop("count of 1-10 sent to output")
  paste(format(n, big.mark = ",", trim = TRUE), collapse = " / ")
}
pc  <- function(x, d = 1) sprintf(paste0("%.", d, "f"), 100 * x)
ci  <- function(v, d = 1, k = 100) paste0(sprintf(paste0("%.", d, "f [%.", d, "f, %.", d, "f]  "),
         k * v[1], k * v[2], k * v[3]), if (v[4] < .001) "p < .001" else sprintf("p = %.3f", v[4]))
plus36 <- function(d, m = 36) {            # calendar months after a date
  lt <- as.POSIXlt(d); dd <- lt$mday; lt$mday <- 1; lt$mon <- lt$mon + m
  first <- as.Date(lt); l2 <- as.POSIXlt(first); l2$mon <- l2$mon + 1
  last <- as.integer(format(as.Date(l2) - 1, "%d"))
  first + pmin(dd, last) - 1
}
# Linear regression, heteroskedasticity-robust (HC2) or cluster-robust (CR1) errors.
# Returns estimate, 95% CI and p for one coefficient.
rob <- function(formula, data, term = "z", cluster = NULL) {
  m <- lm(formula, data); X <- model.matrix(m); u <- resid(m)
  B <- solve(crossprod(X)); n <- nrow(X); k <- ncol(X)
  if (is.null(cluster)) {
    h <- rowSums((X %*% B) * X); V <- B %*% crossprod(X * (u / sqrt(1 - h))) %*% B; df <- n - k
  } else {
    S <- rowsum(X * u, cluster); G <- nrow(S)
    V <- B %*% crossprod(S) %*% B * G / (G - 1) * (n - 1) / (n - k); df <- G - 1
  }
  b <- coef(m)[[term]]; se <- sqrt(V[term, term]); q <- qt(.975, df)
  c(b, b - q * se, b + q * se, 2 * pt(-abs(b / se), df), se)
}

# ---- 1. Read ----------------------------------------------------------------
rel <- read.csv(f_("releases.csv"), stringsAsFactors = FALSE, na.strings = "")
ev  <- read.csv(f_("returns_arrests.csv"), stringsAsFactors = FALSE)
mis <- read.csv(f_("misconducts.csv"), stringsAsFactors = FALSE)
crs <- read.csv(f_("course_records.csv"), stringsAsFactors = FALSE)
xl  <- f_("Application_log_F13-S20.xlsx")
log <- as.data.frame(suppressMessages(readxl::read_excel(xl, sheet = "Log")))
itk <- as.data.frame(suppressMessages(readxl::read_excel(xl, sheet = "Intakes")))
names(log) <- c("app","term","fac","study_id","slip","hs","cl1","m12","elig","interview",
                "num","offer","result","remarks")
names(itk) <- c("term","fac","first","seats","by","remarks")
itk <- itk[!is.na(itk$fac), ]                              # drops the footnote row
for (v in c("reception_date","ged_date","min_date","release_date")) rel[[v]] <- as.Date(rel[[v]])
ev$event_date <- as.Date(ev$event_date); mis$misconduct_date <- as.Date(mis$misconduct_date)
log$offer <- as.Date(log$offer); log$slip <- as.Date(log$slip); itk$first <- as.Date(itk$first)
rel$key <- paste(rel$study_id, rel$release_no); ev$key <- paste(ev$study_id, ev$release_no)
ev$release_date <- rel$release_date[match(ev$key, rel$key)]
itk$intake <- paste(itk$term, itk$fac); log$intake <- paste(log$term, log$fac)
log$first <- itk$first[match(log$intake, itk$intake)]
log$DP <- grepl("^DP", log$remarks)                        # seat filled by the Director
FU  <- as.Date("2024-06-30")                               # last day of return records
CUT <- as.Date("2021-06-30")                               # last release with 36 full months
RET <- c("TPV","CPV","NCC")                                # returns. WRT (writ) is not a return
returned <- function(d, codes, months = 36) {              # event of this type within the window?
  k <- ev$event_code %in% codes & ev$event_date <= plus36(ev$release_date, months)
  as.integer(d$key %in% ev$key[k])
}

# ---- 2. The intakes and the draws -------------------------------------------
hdr("INTAKES AND DRAWS")
stopifnot(identical(log$elig == "Y", log$hs == "Y" & log$cl1 == "Y" & log$m12 == "Y"))
lot <- log[!is.na(log$num), ]
# Were numbers really drawn? Compare number with order of application.
chk <- sapply(split(lot, lot$intake), function(g)
  c(order = cor(g$num, rank(seq_along(g$num)), method = "spearman"), n = nrow(g)))
bad <- colnames(chk)[chk["order", ] > 0.999]
say("Methods", "Applications in log / men who applied", cnt(c(nrow(log), length(unique(log$study_id)))))
say("Methods", "Intakes in log / intakes with numbers on slips", paste(nrow(itk), ncol(chk), sep = " / "))
say("Methods", "Intakes where numbers run exactly in order of application", paste(bad, collapse = "; "))
say("Methods", "  largest |rank correlation| in the other intakes",
    sprintf("%.2f", max(abs(chk["order", !colnames(chk) %in% bad]))))
el <- log[log$elig == "Y", ]
w <- function(v, g) v - ave(v, g)
say("Methods", "Interview score by order of application, eligible men, within intake (r)",
    sprintf("%.2f", cor(w(el$interview, el$intake), w(as.numeric(ave(seq_len(nrow(el)), el$intake, FUN = seq_along)), el$intake))))
good <- log[log$intake %in% setdiff(colnames(chk), bad), ]
L <- good[!is.na(good$num), ]
say("Table 1", "Lotteries used", length(unique(L$intake)))
say("Table 1", "  applications / denied as ineligible / Director's choice / in draw",
    cnt(c(nrow(good), sum(good$elig == "N"), sum(good$DP), nrow(L))))
stopifnot(nrow(good) == sum(good$elig == "N") + sum(good$DP) + nrow(L))
say("Methods", "  new seats, total", sum(itk$seats[itk$intake %in% L$intake]))

# ---- 3. One record per man: his first lottery, and his first release after it ----
build <- function(L) {
  L$z    <- as.integer(!is.na(L$offer))                    # offered a seat at this intake
  L$zini <- as.integer(!is.na(L$offer) & L$offer == ave(as.numeric(L$offer), L$intake,
                         FUN = function(x) min(x, na.rm = TRUE)))   # offered before term began
  a <- L[order(L$first, L$num), ]; a <- a[!duplicated(a$study_id), ]
  enr <- log$first[log$result == "Enrolled"]; names(enr) <- log$study_id[log$result == "Enrolled"]
  stopifnot(!anyDuplicated(names(enr)))
  a$enrolled_on <- enr[a$study_id]
  stopifnot(!any(a$enrolled_on < a$first, na.rm = TRUE))   # nobody had been a student before
  r <- merge(a[, c("study_id","first")], rel, by = "study_id")
  r <- r[r$release_date > r$first, ]; r <- r[order(r$study_id, r$release_date), ]
  r <- r[!duplicated(r$study_id), ]; r$first <- NULL
  merge(a, r, by = "study_id", all.x = TRUE)
}
prep <- function(q) {
  q$status <- ifelse(is.na(q$release_date) | q$release_type %in% c("DET","DEC"), "A",
              ifelse(q$release_date > CUT, "B", "OK"))
  q$ret <- returned(q, RET); q$tpv <- returned(q, "TPV"); q$new <- returned(q, c("CPV","NCC"))
  q$arr <- returned(q, "ARR"); q$ret12 <- returned(q, RET, 12); q$ret24 <- returned(q, RET, 24)
  q$enr <- as.integer(!is.na(q$enrolled_on) & !is.na(q$release_date) & q$enrolled_on < q$release_date)
  tot <- tapply(crs$credits_earned, crs$study_id, sum); cr <- tot[q$study_id]
  q$credits <- ifelse(is.na(cr), 0, cr)
  # (a handful of misconduct rows are exact duplicates and are dropped by unique())
  # misconducts before the intake, and in the 12 months after the first class
  mm <- unique(mis); i <- match(mm$study_id, q$study_id); mm <- mm[!is.na(i), ]; i <- i[!is.na(i)]
  pre <- mm$misconduct_date < q$first[i]
  post <- !pre & mm$misconduct_date <= plus36(q$first[i], 12) & mm$misconduct_class == 1
  q$pre  <- tabulate(i[pre], nrow(q)); q$post1 <- as.integer(tabulate(i[post], nrow(q)) > 0)
  q$prerate <- q$pre / pmax(as.numeric(q$first - q$reception_date) / 365.25, .25)
  q$wait <- as.numeric(q$release_date - q$first) / 30.4375
  q$race3 <- ifelse(q$race_eth == "W", "W", ifelse(q$race_eth == "B", "B", "HO"))
  q$lsimiss <- as.integer(is.na(q$lsi_r)); q$lsi <- ifelse(is.na(q$lsi_r), mean(q$lsi_r, na.rm = TRUE), q$lsi_r)
  q
}
Q <- prep(build(L)); S <- Q[Q$status == "OK", ]
two <- function(x, z) c(sum(x[z == 1]), sum(x[z == 0]))     # offered, not offered
hdr("TABLE 1. FLOW (offered a seat / not offered)")
say("Table 1", "Men in their first lottery (total)", cnt(nrow(Q)))
say("Table 1", "Men, offered / not offered", cnt(two(rep(1, nrow(Q)), Q$z)))
say("Table 1", "  not released by 31 Dec 2022, died, or released to a detainer", cnt(two(Q$status == "A", Q$z)))
say("Table 1", "  released after 30 June 2021 (less than 36 months' records)", cnt(two(Q$status == "B", Q$z)))
say("Table 1", "  analyzed", cnt(two(Q$status == "OK", Q$z)))
say("Table 1", "  analyzed, percent", paste(pc(tapply(Q$status == "OK", Q$z, mean)[c("1","0")]), collapse = " / "))
say("Methods", "  offered at this intake: enrolled / declined or did not appear",
    cnt(c(sum(Q$z == 1 & Q$result == "Enrolled"), sum(Q$z == 1 & Q$result != "Enrolled"))))
say("Check only", "  difference in percent analyzed", ci(rob(I(status == "OK") ~ z + intake, Q)))
say("Methods", "Analyzed, total / not analyzed, total", cnt(c(nrow(S), nrow(Q) - nrow(S))))

# ---- 4. Baseline ------------------------------------------------------------
hdr("TABLE 2. MEN ANALYZED AT BASELINE (offered / not offered / standardized difference)")
bl <- function(lab, x, pct = FALSE) {
  a <- x[S$z == 1]; b <- x[S$z == 0]; ma <- mean(a, na.rm = TRUE); mb <- mean(b, na.rm = TRUE)
  d <- (ma - mb) / sqrt((var(a, na.rm = TRUE) + var(b, na.rm = TRUE)) / 2)
  if (pct) { cnt(c(sum(a), sum(b), sum(!a), sum(!b)))
    say("Table 2", lab, sprintf("%.1f / %.1f / %.2f", 100 * ma, 100 * mb, d))
  } else say("Table 2", lab, sprintf("%.1f (%.1f) / %.1f (%.1f) / %.2f", ma, sd(a, na.rm = TRUE), mb, sd(b, na.rm = TRUE), d))
}
bl("Age at reception, mean (SD)", S$age_at_reception)
bl("Prior arrests, mean (SD)", S$prior_arrests)
bl("LSI-R score, mean (SD), men with a score", S$lsi_r)
bl("Interview score, mean (SD)", S$interview)
bl("Misconducts before the intake, mean (SD)", S$pre)
bl("White, %", S$race_eth == "W", TRUE); bl("Black, %", S$race_eth == "B", TRUE)
bl("Hispanic or other, %", S$race3 == "HO", TRUE)
for (o in c("VIO","PROP","DRUG","PO","OTH")) bl(paste("Offense", o, "%"), S$offense_group == o, TRUE)
bl("Diploma or GED at reception, %", S$hs_ged_at_reception == "Y", TRUE)
bl("Facility N, %", S$facility == "N", TRUE)
say("Table 2", "Men with no LSI-R score / with a score, both groups together", cnt(c(sum(S$lsimiss), sum(!S$lsimiss))))
say("Results", "Misconducts before intake, difference with intake terms", ci(rob(pre ~ z + intake, S), 2, 1))
covs <- c("age_at_reception","prior_arrests","lsi","lsimiss","interview","pre",
          "race3","offense_group","hs_ged_at_reception")
fr <- lm(reformulate(c(covs, "intake"), "z"), S); f0 <- lm(z ~ intake, S)
say("Results", "Joint test that baseline items predict the offer, p", sprintf("%.2f", anova(f0, fr)$"Pr(>F)"[2]))

# ---- 5. Main results --------------------------------------------------------
hdr("TABLE 3. WITHIN 36 MONTHS OF RELEASE (offered / not offered; difference adjusted for intake)")
main <- list()
for (o in list(c("ret","Returned to custody, any reason"), c("tpv","  as technical parole violator"),
               c("new","  for a new conviction or commitment"), c("arr","Arrested in Pennsylvania before any return"))) {
  y <- S[[o[1]]]; s <- two(y, S$z); r <- rob(reformulate(c("z","intake"), o[1]), S); main[[o[1]]] <- r
  say("Table 3", o[2], paste0(cnt(s), "   ", paste(pc(s / two(rep(1, nrow(S)), S$z)), collapse = " / "), "   ", ci(r)))
}
say("Check only", "Percent returned if not offered, at the offered men's mix of intakes", pc(mean(S$ret[S$z == 1]) - main$ret[1]))
say("Results", "Standard error of main difference / smallest true difference with 80% power",
    sprintf("%.1f / %.1f", 100 * main$ret[5], 100 * (qnorm(.975) + qnorm(.8)) * main$ret[5]))
say("Discussion", "Men needed in each group for 80% power to detect 40 v. 36 percent",
    cnt(round(power.prop.test(p1 = .40, p2 = .36, power = .8)$n, -2)))
perm <- replicate(10000, { zz <- ave(S$z, S$intake, FUN = function(v) v[sample.int(length(v))]); zz })
G <- model.matrix(~ intake, S); P <- function(v) v - G %*% solve(crossprod(G), crossprod(G, v))
ry <- P(S$ret); rz <- P(perm); stat <- colSums(rz * c(ry)) / colSums(rz^2)
say("Check only", "Permutation p, 10,000 redraws within intake", sprintf("%.2f", mean(abs(stat) >= abs(main$ret[1]) - 1e-12)))

hdr("ENROLLMENT AND COURSEWORK")
fs <- rob(enr ~ z + intake, S)
say("Results", "Not offered, but enrolled later and before release, %", ifelse(abs(mean(S$enr[S$z == 0]) - .2) < .05, "about one in five (exact figure withheld)", "check"))
say("Results", "Offered, and enrolled before release, %", ifelse(mean(S$enr[S$z == 1]) > .9, "more than 90 (exact figure withheld)", "check"))
say("Results", "Difference in enrollment made by the offer, points", pc(fs[1], 0))
say("Results", "Mean credits earned, offered / not offered", sprintf("%.1f / %.1f", mean(S$credits[S$z == 1]), mean(S$credits[S$z == 0])))
say("Results", "Offered men with 12 or more credits: number, %", paste(cnt(sum(S$credits[S$z == 1] >= 12)), pc(mean(S$credits[S$z == 1] >= 12), 0)))
tsls <- function(d) {                                      # offer as instrument for enrollment
  X <- model.matrix(~ enr + intake, d); Z <- model.matrix(~ z + intake, d); A <- solve(crossprod(Z, X))
  b <- A %*% crossprod(Z, d$ret); u <- c(d$ret - X %*% b); n <- nrow(X); k <- ncol(X)
  V <- A %*% crossprod(Z * u) %*% t(A) * n / (n - k); se <- sqrt(V[2, 2]); q <- qt(.975, n - k)
  c(b[2], b[2] - q * se, b[2] + q * se, 2 * pt(-abs(b[2] / se), n - k), se)
}
cace <- tsls(S); say("Table 4", "Effect of enrolling, men who enrolled because offered (2SLS)", ci(cace))

hdr("AFTER THE DRAW, BEFORE RELEASE")
s <- two(S$post1, S$z)
say("Results", "Class 1 misconduct in 12 months after first class", paste0(cnt(s), "   ",
    paste(pc(s / two(rep(1, nrow(S)), S$z)), collapse = " / "), "   ", ci(rob(post1 ~ z + intake, S))))
say("Results", "  shortest time from first class to release, months", sprintf("%.1f", min(S$wait)))
say("Check only", "Months from first class to release, mean", paste(sprintf("%.1f", tapply(S$wait, S$z, mean)[c("1","0")]), collapse = " / "))
say("Check only", "  difference", ci(rob(wait ~ z + intake, S), 1, 1))
say("Response 1.3", "Released on parole, %", paste(pc(tapply(S$release_type == "PAR", S$z, mean)[c("1","0")], 0), collapse = " / "))
say("Response 1.3", "  difference", ci(rob(I(release_type == "PAR") ~ z + intake, S)))

# ---- 6. Sensitivity ---------------------------------------------------------
hdr("TABLE 4. SENSITIVITY (men; difference in points). Group counts withheld where subtraction would give 1-10")
adj <- reformulate(c("z","intake", covs), "ret")
t4 <- function(lab, n, r) say("Table 4", lab, paste0(cnt(n), "   ", ci(r)))
t4("Main analysis", nrow(S), main$ret)
t4("Adjusted for baseline characteristics", nrow(S), rob(adj, S))
say("Results", "Main result adjusted for misconducts before intake only", ci(rob(ret ~ z + pre + intake, S)))
t4("Counting only offers made before term began", nrow(S), rob(ret ~ zini + intake, S, "zini"))
B <- prep(build(lot)); Bs <- B[B$status == "OK", ]
t4("Putting back the two intakes numbered in order", nrow(Bs), rob(ret ~ z + intake, Bs))
K <- Q[Q$status != "A", ]                                  # all released, partial follow-up used
e1 <- ev[ev$event_code %in% RET, ]; K$evd <- e1$event_date[match(K$key, e1$key)]
end <- plus36(K$release_date); K$time <- as.numeric(pmin(K$evd, end, FU, na.rm = TRUE) - K$release_date)
K$d <- as.integer(!is.na(K$evd) & K$evd <= pmin(end, FU))
km <- function(t, d) { u <- sort(unique(t[d == 1])); s <- 1
  for (x in u) s <- s * (1 - sum(d == 1 & t == x) / sum(t >= x)); 1 - s }
n <- nrow(K); all <- km(K$time, K$d)
K$pv <- sapply(seq_len(n), function(i) n * all - (n - 1) * km(K$time[-i], K$d[-i]))  # pseudo-values
t4("Adding men released July 2021 to Dec 2022 (Kaplan-Meier)", n, rob(pv ~ z + intake, K))
COV <- as.Date("2020-03-16")
t4("Released before 16 March 2020", sum(S$release_date < COV), rob(ret ~ z + intake, S[S$release_date < COV, ]))
t4("Released 16 March 2020 or later", sum(S$release_date >= COV), rob(ret ~ z + intake, S[S$release_date >= COV, ]))
t4("Facility N", sum(S$fac == "N"), rob(ret ~ z + intake, S[S$fac == "N", ]))
t4("Facility S", sum(S$fac == "S"), rob(ret ~ z + intake, S[S$fac == "S", ]))
S$zS <- S$z * (S$fac == "S"); say("Results", "  facility S minus facility N", ci(rob(ret ~ z + zS + intake, S, "zS")))
t4("Return within 12 months", nrow(S), rob(ret12 ~ z + intake, S))
t4("Return within 24 months", nrow(S), rob(ret24 ~ z + intake, S))

# ---- 7. Comparisons without the lottery ---------------------------------------
hdr("FIGURE 1. THE SAME OUTCOME, SEVEN ESTIMATES")
rel$ret <- returned(rel, RET)
ok <- rel[rel$release_date <= CUT & rel$release_type %in% c("PAR","MAX"), ]
ok <- ok[order(ok$study_id, ok$release_no), ]; A <- ok[!duplicated(ok$study_id), ]
enr1 <- log$first[log$result == "Enrolled"]; names(enr1) <- log$study_id[log$result == "Enrolled"]
fa <- tapply(as.numeric(log$first), log$study_id, min); le <- log[log$elig == "Y", ]
fe <- tapply(as.numeric(le$first), le$study_id, min)
before <- function(d, id, rd) { x <- as.numeric(d[id]); !is.na(x) & x < as.numeric(rd) }
A$enr <- as.integer(before(enr1, A$study_id, A$release_date))
A$applied <- before(fa, A$study_id, A$release_date); A$eligible <- before(fe, A$study_id, A$release_date)
tot <- tapply(crs$credits_earned, crs$study_id, sum); A$credits <- ifelse(is.na(tot[A$study_id]), 0, tot[A$study_id]) * A$enr
A$c12 <- as.integer(A$credits >= 12)
A$race_eth <- relevel(factor(A$race_eth), "W"); A$offense_group <- relevel(factor(A$offense_group), "PROP")
say("Methods", "Men with a first qualifying release by 30 June 2021", cnt(nrow(A)))
say("Methods", "  enrolled before release / did not", cnt(c(sum(A$enr), sum(!A$enr))))
no <- A[A$enr == 0, ]
say("Methods", "  men who did not enroll: never applied / never eligible / eligible", cnt(c(sum(!no$applied), sum(no$applied & !no$eligible), sum(no$eligible))))
say("Methods", "    percent of men who did not enroll", paste(pc(c(mean(!no$applied), mean(no$applied & !no$eligible), mean(no$eligible)), 0), collapse = " / "))
say("Results", "    percent returned, same three groups", paste(pc(c(mean(no$ret[!no$applied]), mean(no$ret[no$applied & !no$eligible]), mean(no$ret[no$eligible])), 0), collapse = " / "))
say("Check only", "    percent returned, men who enrolled", pc(mean(A$ret[A$enr == 1]), 0))
say("Results", "Men with 12+ credits: number; percent returned / all others", paste(cnt(sum(A$c12)), ";", paste(pc(tapply(A$ret, A$c12, mean)[c("1","0")], 0), collapse = " / ")))
say("Results", "LSI-R score missing, men / percent", paste(cnt(sum(is.na(A$lsi_r))), "/", pc(mean(is.na(A$lsi_r)))))
# LSI-R: 20 imputations, normal regression with a bootstrap draw of the parameters; Rubin's rules
impf <- lsi_r ~ age_at_reception + prior_arrests + race_eth + offense_group + facility + hs_ged_at_reception +
                release_type + enr + ret
M <- 20; na <- is.na(A$lsi_r)
imp <- lapply(seq_len(M), function(i) { o <- A[!na, ]; m <- lm(impf, o[sample.int(nrow(o), replace = TRUE), ])
  d <- A; d$lsi <- d$lsi_r; d$lsi[na] <- predict(m, A[na, ]) + rnorm(sum(na), 0, summary(m)$sigma); d })
pool <- function(R) { b <- mean(R[, 1]); W <- mean(R[, 2]^2); BB <- var(R[, 1]); se <- sqrt(W + (1 + 1 / M) * BB)
  c(b, b - 1.96 * se, b + 1.96 * se, 2 * pnorm(-abs(b / se)), se) }
rhs <- "age_at_reception + prior_arrests + lsi + race_eth + offense_group + facility"
obs <- function(term, keep = rep(TRUE, nrow(A))) pool(t(sapply(imp, function(d)
  rob(as.formula(paste("ret ~", term, "+", rhs)), d[keep, ], term)[c(1, 5)])))
o1 <- obs("c12"); o2 <- obs("enr")
# 1:1 nearest-neighbor match on the propensity score, without replacement, caliper 0.2 SD of the logit
psm <- function(d) { g <- glm(as.formula(paste("enr ~", rhs, "+ hs_ged_at_reception")), binomial, d); lp <- predict(g)
  t <- which(d$enr == 1); t <- t[order(-lp[t])]; cc <- which(d$enr == 0); cal <- .2 * sd(lp); pr <- NULL
  for (i in t) { dd <- abs(lp[cc] - lp[i]); j <- which.min(dd); if (dd[j] <= cal) { pr <- rbind(pr, c(i, cc[j])); cc <- cc[-j] } }
  x <- d$ret[pr[, 1]] - d$ret[pr[, 2]]
  sm <- function(v) (mean(v[pr[, 1]]) - mean(v[pr[, 2]])) / sqrt((var(v[d$enr == 1]) + var(v[d$enr == 0])) / 2)
  X <- model.matrix(as.formula(paste("~", rhs)), d)[, -1]
  c(mean(x), sd(x) / sqrt(length(x)), nrow(pr), max(abs(apply(X, 2, sm)))) }
pm <- t(sapply(imp, psm)); o3 <- pool(pm)
o4 <- obs("enr", A$eligible)
le <- le[order(le$first), ]; fi <- le[!duplicated(le$study_id), ]      # score at first eligible application
for (i in seq_len(M)) imp[[i]]$iv <- fi$interview[match(A$study_id, fi$study_id)] / 10
o5 <- pool(t(sapply(imp, function(d) rob(as.formula(paste("ret ~ enr + iv +", rhs)), d[A$eligible, ], "enr")[c(1, 5)])))
say("Figure 1", "12+ credits v. all other men, regression", ci(o1))
say("Figure 1", "Enrolled v. all other men, regression", ci(o2))
say("Figure 1", "Enrolled v. all other men, propensity-score match", ci(o3))
say("Response 2.1", "  matched pairs, fewest and most over imputations", paste(cnt(range(pm[, 3])), "  largest std. difference after matching",
    sprintf("%.2f", max(pm[, 4]))))
say("Figure 1", "Enrolled v. eligible applicants who did not enroll, regression", ci(o4))
say("Figure 1", "  the same, interview score added", ci(o5))
say("Figure 1", "  men in those two comparisons: all / enrolled / did not", cnt(c(sum(A$eligible), sum(A$eligible & A$enr == 1), sum(A$eligible & A$enr == 0))))
say("Figure 1", "Lottery: enrolled because offered a seat", ci(cace)); say("Figure 1", "Lottery: offered a seat", ci(main$ret))
# LSI-R in or out
nl <- rob(ret ~ enr + age_at_reception + prior_arrests + race_eth + offense_group + facility, A, "enr")
say("Response 2.4", "Enrolled v. all other men, LSI-R left out", ci(nl))
# all releases, clustered on the man
ok$enr <- as.integer(before(enr1, ok$study_id, ok$release_date))
# (number of releases not printed: a small count could be worked out from it)
say("Response 2.7", "Enrolled v. others, every release, clustered by man",
    ci(rob(ret ~ enr + age_at_reception + prior_arrests + race_eth + offense_group + facility, ok, "enr", ok$study_id)))
# Interview score and return among eligible men who never had a seat
no$iv <- fi$interview[match(no$study_id, fi$study_id)] / 10
say("Results", "Return per 10 interview points, eligible men never enrolled (points)", ci(rob(ret ~ iv, no[no$eligible, ], "iv")))

# ---- 8. Race/ethnicity -------------------------------------------------------
hdr("TABLE 5. RETURNS BY RACE/ETHNICITY (returned / men / percent)")
row5 <- function(lab, x) { k <- c(sum(x), sum(!x)); cnt(k); say("Table 5", lab, sprintf("%s / %s / %s", cnt(k[1]), cnt(length(x)), pc(mean(x)))) }
for (f in c("N","S")) for (w in c(TRUE, FALSE)) for (e in 1:0) {
  g <- A$facility == f & (A$race_eth == "W") == w & A$enr == e
  row5(paste0("Facility ", f, ", ", ifelse(w, "White", "Black/Hispanic/other"), ", ", ifelse(e, "enrolled", "did not enroll")), A$ret[g] == 1) }
S$white <- S$race_eth == "W"
for (w in c(TRUE, FALSE)) { for (e in 1:0)
  row5(paste0("Lottery, ", ifelse(w, "White", "Black/Hispanic/other"), ", ", ifelse(e, "offered", "not offered")), S$ret[S$white == w & S$z == e] == 1)
  say("Table 5", "  difference, adjusted for intake", ci(rob(ret ~ z + intake, S[S$white == w, ]))) }
# Intake terms differ by group here too, so this is exactly the gap between the two estimates above
S$zw <- S$z * !S$white; say("Results", "  second minus first (difference of differences)", ci(rob(ret ~ z + zw + intake * white, S, "zw")))
# Access: men at the first release on their present sentence (release_no 1)
R1 <- rel[rel$release_no == 1, ]; R1$ap <- before(fa, R1$study_id, R1$release_date); R1$en <- before(enr1, R1$study_id, R1$release_date)
say("Check only", "First release on present sentence: men White / Black / Hispanic", cnt(as.integer(table(R1$race_eth)[c("W","B","H")])))
say("Results", "  % who applied before release", paste(pc(tapply(R1$ap, R1$race_eth, mean)[c("W","B","H")], 0), collapse = " / "))
say("Results", "  % who enrolled before release", paste(pc(tapply(R1$en, R1$race_eth, mean)[c("W","B","H")], 0), collapse = " / "))
# Applications denied as ineligible. Race comes from the release file, so applicants not in it are left out
ap <- data.frame(race = rel$race_eth[match(log$study_id, rel$study_id)], den = log$elig == "N", nohs = log$hs != "Y",
                 lottery = log$intake %in% L$intake)
den <- function(d) paste(pc(tapply(d$den, d$race, mean)[c("W","B","H")], 0), collapse = " / ")   # no race = dropped by tapply
say("Results", "% of applications denied, White / Black / Hispanic, 14 lotteries", den(ap[ap$lottery, ]))
say("Results", "% of applications denied, White / Black / Hispanic, all 26 intakes", den(ap))
hs <- ap[ap$lottery & ap$race %in% c("W","B","H"), ]        # share failing the diploma or GED rule
say("Results", "% with no diploma or GED, White / Black and Hispanic, 14 lotteries",
    paste(pc(c(mean(hs$nohs[hs$race == "W"]), mean(hs$nohs[hs$race != "W"])), 0), collapse = " / "))

# ---- 9. Pandemic, and what was wrong in the submitted version ------------------
hdr("PANDEMIC")
say("Methods", "Analyzed men released 16 March 2020 or later: number, %", paste(cnt(sum(S$release_date >= COV)), pc(mean(S$release_date >= COV), 0)))
say("Methods", "Analyzed men with 36 months wholly before 16 March 2020: number, %", paste(cnt(sum(plus36(S$release_date) < COV)), pc(mean(plus36(S$release_date) < COV), 0)))
rr <- rel[rel$release_type %in% c("PAR","MAX") & rel$release_date <= CUT, ]; rr$yr <- format(rr$release_date, "%Y")
say("Discussion", "Percent returned within 36 months, all releases of 2016 / 17 / 18 / 19 / 20", paste(pc(tapply(rr$ret, rr$yr, mean)[1:5], 0), collapse = " / "))
hdr("SUBMITTED VERSION (response, page 1)")
tt <- tapply(crs$credits_earned, crs$study_id, sum); p12 <- as.integer(ifelse(is.na(tt[rel$study_id]), 0, tt[rel$study_id]) >= 12)
sm <- as.integer(rel$key %in% ev$key[ev$event_code != "ARR" & as.numeric(ev$event_date - ev$release_date) <= 1096])
say("Response", "Submitted Table 2 reproduced: returned, participants / comparison", cnt(c(sum(sm[p12 == 1]), sum(sm[p12 == 0]))))
say("Response", "  men in participant / comparison group (releases)", cnt(c(sum(p12), sum(!p12))))
say("Response", "Releases / men", cnt(c(nrow(rel), length(unique(rel$study_id)))))
say("Response", "Releases after 30 June 2021", cnt(sum(rel$release_date > CUT)))
say("Check only", "Writ holds in file", cnt(sum(ev$event_code == "WRT")))
say("Response", "Deaths in custody and detainer releases counted as successes", cnt(sum(rel$release_type %in% c("DET","DEC"))))

# ---- 10. Figure 1 -------------------------------------------------------------
png("figure1.png", width = 6.5, height = 3.7, units = "in", res = 300, pointsize = 10)
par(mar = c(4.2, 17.2, .6, .6), family = "serif")
est <- 100 * rbind(o1, o2, o3, o4, o5, cace, main$ret)[, 1:3]; y <- c(8, 7, 6, 5, 4, 2.6, 1.6)
plot(NA, xlim = c(-30, 12), ylim = c(1, 8.5), axes = FALSE, xlab = "", ylab = "")
abline(v = 0, col = "grey45"); abline(h = 3.3, lty = 3, col = "grey60")
segments(est[, 2], y, est[, 3], y, lwd = 1.8); points(est[, 1], y, pch = c(1, 1, 1, 1, 1, 15, 15), cex = 1.25, bg = "white", lwd = 1.6)
text(est[, 1], y + .34, sub("-", "−", sprintf("%.1f", est[, 1])), cex = .85)
axis(1, at = seq(-30, 10, 10), labels = c("−30", "−20", "−10", "0", "+10"))
axis(2, at = y, las = 1, tick = FALSE, line = -.5, cex.axis = .92, labels = c(
  "12+ credits v. all other men", "Enrolled v. all other men", "Enrolled v. all other men, matched",
  "Enrolled v. eligible, did not enroll", "Same, interview score added", "Lottery: enrolled because offered", "Lottery: offered v. not offered"))
mtext("Difference in return within 36 months, percentage points", 1, line = 2.5, cex = .95)
mtext("Without the lottery", 2, line = 16, at = 6, cex = .9, font = 3); mtext("Lottery", 2, line = 16, at = 2.1, cex = .9, font = 3)
invisible(dev.off())
cat("\nDone. ", R.version.string, "\n", sep = "")

# =============================================================================
# OUTPUT TO EXPECT (comments, not executed)
# =============================================================================
# == INTAKES AND DRAWS
# Methods        | Applications in log / men who applied                              | 2,547 / 1,554
# Methods        | Intakes in log / intakes with numbers on slips                     | 26 / 16
# Methods        | Intakes where numbers run exactly in order of application          | Fall 2018 S; Spring 2017 S
# Methods        |   largest |rank correlation| in the other intakes                  | 0.16
# Methods        | Interview score by order of application, eligible men, within intake (r) | -0.35
# Table 1        | Lotteries used                                                     | 14
# Table 1        |   applications / denied as ineligible / Director's choice / in draw | 1,397 / 446 / 12 / 939
# Methods        |   new seats, total                                                 | 236
#
# == TABLE 1. FLOW (offered a seat / not offered)
# Table 1        | Men in their first lottery (total)                                 | 619
# Table 1        | Men, offered / not offered                                         | 157 / 462
# Table 1        |   not released by 31 Dec 2022, died, or released to a detainer     | 17 / 40
# Table 1        |   released after 30 June 2021 (less than 36 months' records)       | 19 / 59
# Table 1        |   analyzed                                                         | 121 / 363
# Table 1        |   analyzed, percent                                                | 77.1 / 78.6
# Methods        |   offered at this intake: enrolled / declined or did not appear    | 143 / 14
# Check only     |   difference in percent analyzed                                   | 2.4 [-4.7, 9.4]  p = 0.509
# Methods        | Analyzed, total / not analyzed, total                              | 484 / 135
#
# == TABLE 2. MEN ANALYZED AT BASELINE (offered / not offered / standardized difference)
# Table 2        | Age at reception, mean (SD)                                        | 34.1 (9.9) / 33.6 (8.8) / 0.05
# Table 2        | Prior arrests, mean (SD)                                           | 5.9 (4.6) / 5.4 (4.3) / 0.12
# Table 2        | LSI-R score, mean (SD), men with a score                           | 24.4 (4.7) / 23.8 (5.2) / 0.11
# Table 2        | Interview score, mean (SD)                                         | 64.9 (9.3) / 65.6 (10.3) / -0.07
# Table 2        | Misconducts before the intake, mean (SD)                           | 0.8 (1.1) / 1.0 (1.7) / -0.20
# Table 2        | White, %                                                           | 54.5 / 52.3 / 0.04
# Table 2        | Black, %                                                           | 29.8 / 33.9 / -0.09
# Table 2        | Hispanic or other, %                                               | 15.7 / 13.8 / 0.05
# Table 2        | Offense VIO %                                                      | 31.4 / 27.3 / 0.09
# Table 2        | Offense PROP %                                                     | 24.0 / 21.5 / 0.06
# Table 2        | Offense DRUG %                                                     | 24.8 / 24.5 / 0.01
# Table 2        | Offense PO %                                                       | 9.9 / 15.4 / -0.17
# Table 2        | Offense OTH %                                                      | 9.9 / 11.3 / -0.04
# Table 2        | Diploma or GED at reception, %                                     | 80.2 / 86.8 / -0.18
# Table 2        | Facility N, %                                                      | 63.6 / 56.5 / 0.15
# Table 2        | Men with no LSI-R score / with a score, both groups together       | 32 / 452
# Results        | Misconducts before intake, difference with intake terms            | -0.27 [-0.53, -0.01]  p = 0.039
# Results        | Joint test that baseline items predict the offer, p                | 0.35
#
# == TABLE 3. WITHIN 36 MONTHS OF RELEASE (offered / not offered; difference adjusted for intake)
# Table 3        | Returned to custody, any reason                                    | 44 / 144   36.4 / 39.7   -3.9 [-14.1, 6.3]  p = 0.451
# Table 3        |   as technical parole violator                                     | 27 / 78   22.3 / 21.5   0.5 [-8.3, 9.3]  p = 0.912
# Table 3        |   for a new conviction or commitment                               | 17 / 66   14.0 / 18.2   -4.4 [-11.6, 2.8]  p = 0.230
# Table 3        | Arrested in Pennsylvania before any return                         | 31 / 96   25.6 / 26.4   -1.4 [-10.3, 7.5]  p = 0.750
# Check only     | Percent returned if not offered, at the offered men's mix of intakes | 40.3
# Results        | Standard error of main difference / smallest true difference with 80% power | 5.2 / 14.5
# Discussion     | Men needed in each group for 80% power to detect 40 v. 36 percent  | 2,300
# Check only     | Permutation p, 10,000 redraws within intake                        | 0.51
#
# == ENROLLMENT AND COURSEWORK
# Results        | Not offered, but enrolled later and before release, %              | about one in five (exact figure withheld)
# Results        | Offered, and enrolled before release, %                            | more than 90 (exact figure withheld)
# Results        | Difference in enrollment made by the offer, points                 | 73
# Results        | Mean credits earned, offered / not offered                         | 11.0 / 2.6
# Results        | Offered men with 12 or more credits: number, %                     | 52 43
# Table 4        | Effect of enrolling, men who enrolled because offered (2SLS)       | -5.3 [-19.2, 8.5]  p = 0.450
#
# == AFTER THE DRAW, BEFORE RELEASE
# Results        | Class 1 misconduct in 12 months after first class                  | 15 / 59   12.4 / 16.3   -3.1 [-10.4, 4.1]  p = 0.397
# Results        |   shortest time from first class to release, months                | 12.6
# Check only     | Months from first class to release, mean                           | 29.1 / 30.9
# Check only     |   difference                                                       | -1.1 [-3.2, 1.0]  p = 0.313
# Response 1.3   | Released on parole, %                                              | 90 / 85
# Response 1.3   |   difference                                                       | 4.5 [-2.1, 11.2]  p = 0.179
#
# == TABLE 4. SENSITIVITY (men; difference in points). Group counts withheld where subtraction would give 1-10
# Table 4        | Main analysis                                                      | 484   -3.9 [-14.1, 6.3]  p = 0.451
# Table 4        | Adjusted for baseline characteristics                              | 484   -3.8 [-13.9, 6.3]  p = 0.462
# Results        | Main result adjusted for misconducts before intake only            | -3.0 [-13.1, 7.1]  p = 0.563
# Table 4        | Counting only offers made before term began                        | 484   -4.2 [-14.6, 6.2]  p = 0.429
# Table 4        | Putting back the two intakes numbered in order                     | 516   -2.4 [-12.2, 7.4]  p = 0.629
# Table 4        | Adding men released July 2021 to Dec 2022 (Kaplan-Meier)           | 562   -2.1 [-11.6, 7.4]  p = 0.670
# Table 4        | Released before 16 March 2020                                      | 337   -5.5 [-17.6, 6.7]  p = 0.378
# Table 4        | Released 16 March 2020 or later                                    | 147   -4.1 [-23.0, 14.9]  p = 0.671
# Table 4        | Facility N                                                         | 282   2.6 [-10.4, 15.7]  p = 0.692
# Table 4        | Facility S                                                         | 202   -14.6 [-30.5, 1.4]  p = 0.073
# Results        |   facility S minus facility N                                      | -17.2 [-37.8, 3.3]  p = 0.100
# Table 4        | Return within 12 months                                            | 484   -2.9 [-10.6, 4.7]  p = 0.450
# Table 4        | Return within 24 months                                            | 484   -1.4 [-11.1, 8.3]  p = 0.774
#
# == FIGURE 1. THE SAME OUTCOME, SEVEN ESTIMATES
# Methods        | Men with a first qualifying release by 30 June 2021                | 3,199
# Methods        |   enrolled before release / did not                                | 294 / 2,905
# Methods        |   men who did not enroll: never applied / never eligible / eligible | 2,062 / 387 / 456
# Methods        |     percent of men who did not enroll                              | 71 / 13 / 16
# Results        |     percent returned, same three groups                            | 49 / 43 / 40
# Check only     |     percent returned, men who enrolled                             | 32
# Results        | Men with 12+ credits: number; percent returned / all others        | 152 ; 26 / 47
# Results        | LSI-R score missing, men / percent                                 | 261 / 8.2
# Figure 1       | 12+ credits v. all other men, regression                           | -16.3 [-23.5, -9.0]  p < .001
# Figure 1       | Enrolled v. all other men, regression                              | -11.4 [-17.0, -5.8]  p < .001
# Figure 1       | Enrolled v. all other men, propensity-score match                  | -9.7 [-19.6, 0.1]  p = 0.052
# Response 2.1   |   matched pairs, fewest and most over imputations                  | 294 / 294   largest std. difference after matching 0.17
# Figure 1       | Enrolled v. eligible applicants who did not enroll, regression     | -8.0 [-15.1, -0.9]  p = 0.027
# Figure 1       |   the same, interview score added                                  | -4.5 [-11.9, 2.9]  p = 0.234
# Figure 1       |   men in those two comparisons: all / enrolled / did not           | 750 / 294 / 456
# Figure 1       | Lottery: enrolled because offered a seat                           | -5.3 [-19.2, 8.5]  p = 0.450

… (the rest is in the original file)
```

## SJC-25-041R1\_manuscript.docx

[Open the file](output/SJC-25-041R1_manuscript.docx) · Word document, 101 KB

**SIMULATED for a research study - not a real record**

College Courses and Return to Custody: Evidence from Seat Lotteries in Two Pennsylvania Prisons

Samuel Murphy¹ and Tunde Gonzalez²

¹ Formerly Standing Stone College Program, Huntingdon, Pennsylvania (until December 2025)

² Standing Stone College Program, Huntingdon, Pennsylvania

Corresponding author: Tunde Gonzalez, tgonzalez@standingstoneprogram.org

Word count, abstract to references, without tables, figure, and notes: 6,991

Tables: 5. Figures: 1.

Manuscript SJC-25-041, revised March 2026

#### Abstract

**Purpose.** College programs in prison are usually judged by comparing students with men who did not enroll, which cannot separate the courses from the men who take them. Seat lotteries gave a fairer comparison.

**Methods.** From Fall 2015 to Spring 2019 a small college program in two Pennsylvania prisons filled most new seats by drawing numbers among eligible applicants. Using 14 lotteries, we compared 121 men offered a seat with 363 not offered one, each followed for 36 months.

**Results.** Thirty-six percent of men offered a seat returned to custody within 36 months, against 40 percent of those not offered one, a difference of −3.9 percentage points (95% CI \[−14.1, 6.3\]). Findings for technical violations, new convictions, and rearrest were inconclusive.

**Conclusions.** We cannot say that the offer of a college seat lowered return to custody, or that it did not. The data fit a reduction of up to 14 points and an increase of up to 6. They do not support a claim that the program halves returns.

*Keywords:* prison education, college in prison, return to custody, recidivism, randomized lottery, reentry

#### Practice Note

> We studied a small college program in two Pennsylvania prisons. Both authors have worked for it. When more men qualified than there were seats, numbers were drawn. That let us compare men who were offered a seat with similar men who were not.
>
> Within three years of release, about 36 of every 100 men offered a seat were back in custody, against about 40 of every 100 not offered one. A gap that small could be chance. The truth could be anywhere from 14 fewer returns per 100 men to 6 more.
>
> Do not use this study to promise fewer returns or a smaller budget. Do not use it to close a program either. Be wary of figures that compare graduates with everyone else, because those men differed before the first class. If you have more applicants than seats, draw for them and keep the list.

#### Introduction

Between Fall 2015 and Spring 2019, when more men wanted a college seat in two Pennsylvania prisons than there were seats to give, the program that ran the courses put numbered slips in a can. Each eligible man had one slip. Low numbers were offered a seat and high numbers were not. The practice was adopted after complaints about favoritism. It also did what research on prison education has seldom managed. It produced two groups of men who had all asked for college, had all met the same conditions, and differed at the start only by luck.

This article uses those draws to ask a plain question. Were men who were offered a college seat less likely to be back in custody three years after release than men who asked for a seat and did not get one?

The question matters because the usual answer rests on a weak comparison. Most studies set men who took courses beside men who did not. The two groups differ in ways that corrections records capture, such as age and prior arrests, and in ways that they do not, such as patience, family support, and the wish to live differently. A man who applies for college, waits for a term to start, keeps clear of serious misconduct, and then does the reading has shown a good deal about himself before he earns a credit. If he later stays out of prison, it is hard to know how much of that to put down to the courses.

It matters also because of who is asking. A superintendent deciding what to do with two classrooms, or a legislator deciding what to pay for, wants to know what will happen if a seat is added. A comparison of graduates with everyone else does not answer that. Small rural programs feel the difficulty most, because they are seldom studied and the figures quoted on their behalf come from large systems elsewhere.

We find that men offered a seat returned to custody a little less often than men who were not, 36 percent against 40 percent, and that a difference of this size could easily be due to chance. Our data are consistent with a worthwhile benefit, with none, or with a small increase. We then show, with the same program, the same records, and the same outcome, that the comparison most often made would have suggested a benefit several times as large. That figure shrinks when everyone who enrolled is counted, not just those with 12 credits, and again as the comparison group and the adjustment improve.

#### Prior Research

##### What the Reviews Find

Reviews of prison education agree on the direction of the association and have become more careful about what it means. Wilson et al. (2000) pooled 33 evaluations of education, vocational, and work programs and found that participants returned to crime less often than nonparticipants. They also warned that the studies were generally weak in design and that differences between participants and nonparticipants before the programs began might account for the result. Chappell (2004), looking only at postsecondary programs studied in the 1990s, found a similar association. It came from the same kind of comparison.

Davis et al. (2013) took study quality as their starting point. They graded each evaluation by the strength of its design and reported that people who took part in correctional education had 43 percent lower odds of returning to crime or custody than people who did not. That number is quoted in almost every discussion of the subject, often as a 43 percent fall in the rate of return. It is neither a rate nor a settled fact about college. It is a ratio of odds, which overstates the change in risk when the outcome is common; it covers everything from basic literacy to degree courses; and although it rests on the better-designed studies, very few of those assigned people to education at random. When the same group updated the review with a longer run of studies, they reported that in the better-designed studies participants were 28 percent less likely to return to crime or custody, and found no comparable gain in employment (Bozick et al., 2018). Stickle and Schuster (2023), in the most recent review we draw on, again found lower recidivism among participants, with the largest associations for vocational and college programs.

The individual studies behind these reviews are less uniform than a pooled figure suggests. The Three State Recidivism Study (Steurer et al., 2001) compared participants with nonparticipants in Maryland, Minnesota, and Ohio and reported lower rearrest, reconviction, and reincarceration among participants. Batiuk et al. (2005) followed men released in Ohio and found that college was associated with longer time in the community than other forms of education were. Neither could adjust for what was not recorded. That college shows one of the strongest associations is open to two readings. It may be among the most effective forms of education. It is also the form that demands the most of a man before he begins, so that its students may be the most select.

##### Why College Might Matter

There are good reasons to expect some effect. In the general population, schooling lowers the chance of arrest and incarceration (Lochner & Moretti, 2004), and credits may lead to work that competes with crime. College is also a conventional institution of the kind that Sampson and Laub (1993) found could redirect a criminal career, and one of few such institutions inside a prison. It may supply material for a new account of oneself, which Maruna (2001) found among people who had given up crime, or a “hook for change” in the sense of Giordano et al. (2002).

The same theories also explain why the usual comparison misleads. If giving up crime begins with a decision, and enrolling in college is one of the first things a man does after making it, then enrollment is a sign of change as well as a possible cause. Completing a set number of credits is a stronger sign still. A study that defines its participants as the men who finished has partly selected them on the outcome it hopes to explain. What is needed is a way to hold the decision constant: to compare men who have all stepped forward, only some of whom were given the chance.

##### What This Article Adds

This study makes three contributions. First, it uses random assignment to measure the effect of being offered a college seat in prison. Second, it does so in the setting about which least is known, a program of a few instructors in two institutions in rural Pennsylvania. Third, because the records also allow the usual comparison to be made, it shows how far that comparison departs from the lottery for the same program.

#### The Program and Its Seats

Standing Stone College Program is a small nonprofit based in Huntingdon, Pennsylvania. It has taught credit-bearing courses face to face inside Facility N since Fall 2013 and inside Facility S since Fall 2014. Courses are taught by the program’s own instructors and by adjuncts. A partner college awards the credits, which transfer on its transcript. A student normally takes two three-credit courses a term, and a certificate in liberal studies takes 30 credits. What follows comes from the program’s written procedure (Standing Stone College Program, 2019) and from the registrar’s log of applications.

Anyone in either facility may apply. Application slips are collected over about six weeks before each term and entered in the log in the order in which they arrive. To be eligible on the day the term begins, or as near to it as records allow, a man must have a high school diploma or GED on file, no guilty finding for a Class 1 (more serious) misconduct in the past 12 months, and at least 12 months to serve before his minimum date, the earliest date on which he can be paroled. Race, age, offense, and risk score are not considered. Every applicant has a ten-minute interview and is scored from 0 to 100 on preparation and seriousness of purpose.

The number of new seats is set by the room and the teaching load before applications open. Students already enrolled keep their places. How new seats are filled has changed twice. Through Spring 2015, and again from Fall 2019, they went to eligible applicants in order of interview score. From Fall 2015 through Spring 2019, when there were more eligible applicants than seats, they were filled by lottery. Numbered slips, one for each eligible applicant, were drawn from a can with the education principal present, and seats were offered in order of the number drawn. The interview took place but its score was not used. The Director could fill up to two seats at an intake before the draw, and the log marks those men. If a man declined his seat or had not appeared by the second class, it went to the next number. A man who got no seat could apply again at any later intake, with no priority for having waited.

A student may withdraw without penalty. One who is found guilty of a Class 1 misconduct is removed for the term and may apply again after 12 clear months. Courses broken off by release or transfer are recorded as withdrawals. Teaching in person stopped on 16 March 2020 because of the pandemic, courses then under way were recorded as incomplete, and there was no new intake until Fall 2022.

#### Methods

##### Data

The Department of Corrections supplied three files under a data use agreement: every release between 1 January 2016 and 31 December 2022 of men assigned to either facility (4,564 releases of 4,059 men); returns to custody and in-state arrests after those releases, received through 30 June 2024; and guilty findings for misconduct before release. The program supplied its course records and the application log, which covers 26 intakes from Fall 2013 to Spring 2020 and holds 2,547 applications from 1,554 men. The registrar replaced Department numbers in the program’s files with study numbers, and we worked only with those.

##### Who Was Compared With Whom

The comparison is between two groups of men who applied for college in the same prison in the same term, were found eligible, and had a number drawn. One group was offered a seat. The other was not.

Numbers appear in the log for 16 intakes. We checked each by comparing the order of the numbers with the order of application, which should be unrelated if slips were drawn blind. In 14 intakes they were (the largest rank correlation was .16). In the other two, both at Facility S, the numbers run exactly in the order in which applications arrived. For Fall 2018 the log explains why: the registrar was out sick, and the person covering gave out numbers as slips came in. For Spring 2017 there is no remark, but the pattern is the same and could not plausibly arise from a draw. First come, first served is not a lottery. Men who applied early tended to have higher interview scores (within intakes, *r* = −.35 between score and place in line), so early applicants and late ones are not alike. We set both intakes aside and report below what happens if they are put back. At one other intake the log notes that the draw was redone after two slips stuck together. We used the second draw, as the program did.

The 14 lotteries had 236 new seats and 1,397 applications. Of these, 446 were denied as ineligible and 12 were filled by the Director before the draw, which left 939 applications in the draws. Because men could apply more than once, we used each man’s first lottery among the 14, giving 619 men, each counted once. None had been a student before. A man belongs to the group his first lottery put him in, whatever happened later. If he was not offered a seat, applied again, and got one, he remains in the not-offered group. Moving him would undo the draw, since men who try again are not a random selection of those who were turned away.

Table 1 follows the 619 men to the analysis. For each we took the first release after the lottery. Men were left out for two reasons. Some had no release to the community that we could follow: they had not been released by the end of 2022, had died in custody, or had been released to the custody of another jurisdiction on a detainer. Others were released after 30 June 2021, too late for 36 months of records. Both reasons arise after the draw, so we checked whether they fell unevenly. They did not: 77.1 percent of men offered a seat and 78.6 percent of men not offered one were analyzed. The analysis covers 484 men, 121 offered a seat and 363 not.

**Table 1.** How the men analyzed were arrived at

[TABLE]

*Note.* The first four rows count applications, the rest count men. Sixteen intakes had numbered slips; two of these, where numbers were given in order of arrival, were set aside before the first row. The three reasons in the first exclusion are combined to protect small counts.

##### Outcomes

The main outcome is return to the custody of the Department within 36 calendar months of release, for any reason. We then split it into returns for a technical violation of parole and returns for a new crime, the latter being men returned as convicted parole violators or on a new court commitment. Men brought back briefly on a court writ in a matter older than the release, and then let go, were not counted as returned. The fourth outcome is a first arrest in Pennsylvania within 36 months. The arrest file stops at a man’s first return to custody, so this is arrest before any return, and out-of-state arrests are not in it.

We also looked at one outcome inside the prison, a guilty finding for a Class 1 misconduct in the 12 months after the first class. All the men analyzed were still in custody throughout those 12 months.

##### Offer and Enrollment

We define participation by enrollment, not by completion. A participant is any man who took up a seat, including one who left after three weeks. The main comparison goes a step further back and is made by offer, because the offer is what the lottery assigned. It answers the question an administrator faces, which is what follows from making a seat available, given that some men will decline it, withdraw, or be removed.

Offer and enrollment are close but not identical. A second estimate therefore adjusts for men who were offered a seat and did not enroll, and for men who were not offered one at first but enrolled later. It uses the offer as an instrument for enrollment (Angrist et al., 1996) and gives the average effect of enrolling among men who enrolled because they were offered a seat. It assumes that the offer affected return to custody only through enrollment, which seems reasonable to us but cannot be tested.

##### Analysis

A man’s chance of a seat depended on how many others applied that term, so every comparison is made within intakes. We regressed each outcome on the offer and an indicator for each of the 14 intakes, using ordinary least squares with heteroskedasticity-robust (HC2) standard errors. The coefficient on the offer is the difference in the percentage returned, in points. We report it with a 95 percent confidence interval (CI). Because the differences are adjusted for intake, they do not exactly equal the subtraction of one percentage in a table from the other. As each man appears once, no correction for repeated releases is needed.

The adjusted version of the main analysis adds age at reception, prior arrests, the score on the Level of Service Inventory-Revised (LSI-R, a measure of risk and need), interview score, misconducts before the intake, race/ethnicity, offense, and whether the man had a diploma or GED at reception. Thirty-two of the 484 men had no LSI-R score. They were given the average and an indicator for a missing score, a method that is sound here because the offer was random. We did not adjust for anything that happened after the draw, such as later misconduct, custody level at release, or type of release. Each may be a result of the program. Holding it fixed would remove part of what we want to measure and would make the two groups unlike again.

To include men released after June 2021, we estimated the proportion returned by 36 months with the Kaplan-Meier method, which uses each man’s records for as long as they run, and compared the groups by regression on pseudo-values.

##### The Comparison Without a Lottery

To learn how far the usual comparison can be trusted, we made it. We took all 3,199 men released to the community by 30 June 2021, whether or not they had applied for college, at the first such release on file. Of these, 294 had enrolled with the program before release and 2,905 had not. We compared them in five ways, from the least alike to the most: men with 12 or more credits against all other men; men who had enrolled against all others; the same after matching each enrolled man to one who had not enrolled on an estimated propensity score; men who had enrolled against eligible applicants who had not; and the last again, with the interview score added. The regressions adjust for age, prior arrests, LSI-R, race/ethnicity, offense, and facility, and the match uses these and a diploma or GED at reception. LSI-R scores were missing for 261 men (8.2 percent) and were multiply imputed 20 times.

Of the 2,905 who did not enroll, 71 percent had never applied. Another 13 percent had applied and had never been eligible. Only 16 percent had ever been eligible applicants. Most men in the usual comparison group had not asked for college, and many who asked could not have had it.

##### Choices Made After Seeing the Data

This analysis differs from the first version of the article, which compared men who had earned 12 or more credits with all other releases. The lottery analysis was designed during revision. No plan was registered, and we had already seen overall rates of return. The outcome is still any return within 36 months, but corrected. Brief returns on a court writ no longer count. Deaths in custody, releases to detainers, and releases too late for 36 months of records, all of which the first version kept, are left out. The two intakes were set aside because of the order of their numbers, not because of their results. Comparisons by facility, by race/ethnicity, and by date of release are exploratory. With four outcomes and several subgroups, some differences will look notable by chance, and we treat the 36-month return to custody as the result of the study.

The data use agreement does not allow us to publish any count of persons from 1 to 10, or figures from which one could be worked out. Some categories are combined for this reason, and some figures are given only in approximate form.

#### Results

##### Were the Groups Alike?

Table 2 describes the men on the day of the draw. The groups were similar in age, prior arrests, risk score, and interview score. The largest differences were in earlier misconducts, of which men offered a seat had somewhat fewer, and in having a diploma or GED at reception, which fewer of them had. (All had one by the time of the draw.) Differences of this kind are expected from chance in groups of this size. Taken together, the characteristics in the table did not predict who was offered a seat (*p* = .35). Within intakes, the difference in misconducts was −0.27 per man (95% CI \[−0.53, −0.01\]). Adjusting for it alone gives a main estimate of −3.0 points (95% CI \[−13.1, 7.1\]); adjusting for all the characteristics gives −3.8 (Table 4). We do not test each row, because in a fair draw any difference is due to chance.

**Table 2.** Characteristics of the men analyzed, at the time of the draw

[TABLE]

*Note.* LSI-R = Level of Service Inventory-Revised, scored 0 to 54, higher meaning greater risk and need; the means use the 452 men with a score. The standardized difference is the difference between the groups divided by their average standard deviation. Values are not adjusted for intake.

##### What the Offer Led To

Of the 157 men offered a seat in their first lottery, 143 enrolled that term and 14 declined or did not appear. Among the 484 men analyzed, more than 90 percent of those offered a seat enrolled at some time before release, as did about one in five of those not offered one, who had applied again. The offer raised enrollment by 73 percentage points. Men offered a seat went on to earn an average of 11.0 credits, against 2.6 for men not offered one. Fifty-two of the 121 (43 percent) earned 12 or more.

##### Return to Custody

Within 36 months of release, 44 of the 121 men offered a seat had returned to custody (36.4 percent), as had 144 of the 363 who were not (39.7 percent). Adjusted for intake, the difference was −3.9 percentage points, with a 95 percent confidence interval from −14.1 to 6.3 (*p* = .45; Table 3).

**Table 3.** Outcomes within 36 months of release

[TABLE]

*Note.* Differences are in percentage points, offered minus not offered, adjusted for intake. A negative difference means fewer returns or arrests among men offered a seat. CI = confidence interval.

Technical violations hardly differed. Returns for a new crime were 4.4 points lower among men offered a seat, and first arrests 1.4 points lower, but all three intervals are wide and include zero. Nor was there clear evidence of a change in conduct inside. In the year after the first class, 15 men offered a seat (12.4 percent) and 59 not offered one (16.3 percent) were found guilty of a Class 1 misconduct, a difference of −3.1 points (95% CI \[−10.4, 4.1\]).

Among men who enrolled because they were offered a seat, the estimated effect of enrolling was −5.3 points (95% CI \[−19.2, 8.5\]). This estimate takes account of men who turned the seat down and of men who found their way in later. It is larger than the effect of the offer, as it must be, and no more certain.

##### How Firm Is the Result?

Table 4 repeats the main analysis under other reasonable choices. Adjusting for baseline characteristics leaves the estimate where it was. Counting only offers made before the term began, which depend on nothing but the number drawn, makes almost no difference. Putting back the two intakes that were not drawn by lot, or adding the men released after June 2021, moves the estimate closer to zero. Over 12 and 24 months it is smaller than over 36. Every interval includes zero.

The estimates for the two facilities differ in direction. At Facility S men offered a seat returned less often and at Facility N slightly more often. The difference between the two estimates, −17.2 points, is itself uncertain (95% CI \[−37.8, 3.3\]), and we had no reason beforehand to expect it. We do not read it as evidence that the program works at one prison and not at the other.

**Table 4.** The difference in return to custody under other choices

| **Analysis**                                              | **Men** | **Difference, points** | **95% CI**      |
|-----------------------------------------------------------|---------|------------------------|-----------------|
| Main analysis (Table 3)                                   | 484     | −3.9                   | \[−14.1, 6.3\]  |
| Effect of enrolling, for men who enrolled because offered | 484     | −5.3                   | \[−19.2, 8.5\]  |
| Adjusted for baseline characteristics                     | 484     | −3.8                   | \[−13.9, 6.3\]  |
| Counting only offers made before term began               | 484     | −4.2                   | \[−14.6, 6.2\]  |
| Putting back the two intakes not drawn by lot             | 516     | −2.4                   | \[−12.2, 7.4\]  |
| Adding men released July 2021 to December 2022            | 562     | −2.1                   | \[−11.6, 7.4\]  |
| Released before 16 March 2020                             | 337     | −5.5                   | \[−17.6, 6.7\]  |
| Released on or after 16 March 2020                        | 147     | −4.1                   | \[−23.0, 14.9\] |
| Facility N                                                | 282     | 2.6                    | \[−10.4, 15.7\] |
| Facility S                                                | 202     | −14.6                  | \[−30.5, 1.4\]  |
| Return within 12 months                                   | 484     | −2.9                   | \[−10.6, 4.7\]  |
| Return within 24 months                                   | 484     | −1.4                   | \[−11.1, 8.3\]  |

*Note.* All rows give offered minus not offered, adjusted for intake, for return to custody within 36 months unless stated. The row adding later releases uses the Kaplan-Meier method. Counts by group are not shown, to protect small counts.

The study could have detected a large effect but not a small one. Its standard error of 5.2 points means that a true difference of about 14.5 points would have been needed for an 80 percent chance of a statistically significant result. The confidence interval is the better guide to which effects remain possible.

##### The Same Program Without the Lottery

Had we ignored the draws, we would have reported something quite different. Of the 152 men who had earned 12 or more credits, 26 percent returned within 36 months, against 47 percent of all other men. After adjustment the difference was −16.3 points (95% CI \[−23.5, −9.0\]). Figure 1 shows what happens to it as the comparison improves.

(picture: Seven estimates of the difference in return to custody within 36 months, in percentage points, with 95 percent confidence intervals. Without the lottery: 12 or more credits against all other men, minus 16.3; enrolled against all other men, minus 11.4; the same, matched, minus 9.7; enrolled against eligible applicants who did not enroll, minus 8.0; the same with interview score, minus 4.5. Lottery: enrolled because offered a seat, minus 5.3; offered against not offered, minus 3.9.)

**Figure 1.** One program, one outcome, seven estimates

*Note.* Points are differences in return to custody within 36 months, in percentage points; lines are 95 percent confidence intervals. The 95 percent intervals, from the top, are \[−23.5, −9.0\], \[−17.0, −5.8\], \[−19.6, 0.1\], \[−15.1, −0.9\], \[−11.9, 2.9\], \[−19.2, 8.5\], and \[−14.1, 6.3\]. The first two use 3,199 men; the third uses 294 matched pairs drawn from them; the next two use 750 men who had been eligible applicants (294 enrolled, 456 did not); the lottery estimates use 484.

Counting everyone who enrolled, and not just those who went on to 12 credits, brings the estimate to −11.4. Matching on the propensity score gives −9.7. Restricting the comparison to men who had applied and been eligible gives −8.0. Adding the interview score gives −4.5, close to the lottery estimates, with an interval that includes zero.

The men who did not enroll show why the comparison group matters. Forty-nine percent of those who never applied returned within 36 months, as did 43 percent of those who applied but were never eligible, and 40 percent of those who were eligible. Each step toward a seat was associated with a lower rate of return, and none of these men had taken a course. The interview score points the same way. Among eligible men who never enrolled, each additional 10 points on the interview went with a rate of return 6.8 points lower (95% CI \[−11.2, −2.4\]). Whatever a ten-minute interview picks up, it is related to staying out of prison, and it is not in the Department’s records.

##### Race and Ethnicity

Table 5 gives returns by race/ethnicity. Black, Hispanic, and other men are combined because separate figures within each facility would disclose counts that the data agreement protects. The first four rows compare men who enrolled with men who did not, and carry the same bias as any such comparison. In all four, men who enrolled returned less often. The gap was widest for White men at Facility S and narrowest for White men at Facility N, with no consistent pattern by race.

**Table 5.** Return to custody within 36 months, by race/ethnicity

|                                             | **Enrolled**                  |              |       | **Did not enroll** |              |       |
|---------------------------------------------|-------------------------------|--------------|-------|--------------------|--------------|-------|
| **Group**                                   | **Men**                       | **Returned** | **%** | **Men**            | **Returned** | **%** |
| Facility N, White                           | 93                            | 34           | 36.6  | 888                | 431          | 48.5  |
| Facility N, Black, Hispanic, and other      | 70                            | 21           | 30.0  | 757                | 345          | 45.6  |
| Facility S, White                           | 70                            | 19           | 27.1  | 679                | 315          | 46.4  |
| Facility S, Black, Hispanic, and other      | 61                            | 21           | 34.4  | 581                | 277          | 47.7  |
|                                             | **Offered a seat by lottery** |              |       | **Not offered**    |              |       |
| Both facilities, White                      | 66                            | 24           | 36.4  | 190                | 77           | 40.5  |
| Both facilities, Black, Hispanic, and other | 55                            | 20           | 36.4  | 173                | 67           | 38.7  |

*Note.* The upper rows cover all 3,199 men released to the community by 30 June 2021 and are not a fair test of the program. The lower rows cover the 484 men in the lottery analysis. Percentages are not adjusted. Lottery figures are not given by facility, and groups are combined, to protect small counts.

The last two rows use the lottery. The adjusted difference was −4.2 points for White men (95% CI \[−18.7, 10.2\]) and −3.5 for Black, Hispanic, and other men (95% CI \[−18.5, 11.6\]). Before rounding, the two estimates differ by 0.8 points (95% CI \[−20.0, 21.6\]). We see no sign that the offer of a seat worked differently by race, but the interval is so wide that we could have missed a substantial difference.

Among men at the first release on their present sentence, 34 percent of White men, 36 percent of Black men, and 34 percent of Hispanic men had applied to the program, and 10, 9, and 8 percent had enrolled. In the 14 lotteries, 31, 36, and 36 percent of applications from White, Black, and Hispanic men were denied as ineligible; over all 26 intakes, 31, 31, and 34 percent. Most of the gap in the lotteries came from the schooling rule, which 16 percent of applications from Black and Hispanic men failed, against 12 percent from White men. Applicants with no release on file are left out.

#### Discussion

##### What the Lottery Shows

Of every 100 men offered a college seat, about 36 were back in custody within three years. Of every 100 who applied, qualified, and were not offered one, about 40 were. The difference of 4 in 100 could be chance. The true figure may lie anywhere from 14 fewer to 6 more.

It would be a mistake to read this as proof that the program does nothing. A reduction of 4 points would be worth having, and one of 10, which is within the interval, would be important. It would equally be a mistake to take the 4 points as an established benefit. The lottery speaks against an effect as large as halving and leaves moderate ones open.

A reader may object that counting men who dropped out waters down the result. It does, if the question is what happens to men who finish. But nobody can offer a man a finished certificate. A prison can offer a seat, and some who take it will withdraw, be transferred, be released, or be removed. The figure for offers includes all of that. The figure for enrollment removes the part due to men who never took the seat, and it too is uncertain. No similar correction is available for men who finished, because finishing was not assigned by lot, and the men who would have finished among those not offered a seat cannot be identified. For the same reason we do not report returns by number of credits earned. To earn more credits a man needs time left to serve, a clear record, and the will to carry on, and each of those bears on what happens after release.

##### Why the Usual Comparison Misleads

In Figure 1 the records and the outcome were the same throughout, and the standard adjustments were made each time. What changed was who counted as a student, who they were compared with, and, in the last step, the addition of one score. Counting everyone who enrolled took the estimate from 16 points to 11. Closer comparison groups and the interview score took it to between 4 and 5.

The lottery interval for men who enrolled runs from −19.2 to 8.5 and so includes the estimates above it in the figure. We have not shown that those estimates are wrong. We have shown that they depend on who counts as a student and on comparing students with men who mostly never applied, that men who came closer to a seat returned less often even without one, and that the estimate shrinks once this is taken into account. That is what we would expect if much of the apparent benefit belonged to the men and not to the courses.

Matching did not solve the problem. It works only on what was recorded, and it moved the estimate by less than 2 points. Adding the interview score, a rough measure of motivation, moved it further. Few programs will have random assignment, but many interview applicants. Keeping those scores, and comparing students with eligible applicants who were turned away, would make an ordinary evaluation a good deal more credible.

##### Returns, Race, and Access

A fair chance at education in prison is an equity question whether or not it changes rates of return. Two features of this program bear on it. Application and enrollment were similar for White, Black, and Hispanic men. And from Fall 2015 to Spring 2019 most new seats were filled by a draw that took no account of who a man was. The exceptions were the seats the Director filled and the two intakes run in order of arrival. The eligibility rules come earlier. About a third of applications to the 14 lotteries were denied, under rules on schooling, misconduct, and time to serve that take no notice of race but can still affect groups differently. In the lotteries, denials were somewhat more common for Black and Hispanic applicants, mostly for lack of a diploma or GED, though over all 26 intakes the rates were closer. Our data give no support to a claim that the program narrows or widens racial differences in return to custody. A study able to settle the matter would have to be much larger.

##### The Pandemic

Nearly every man in this study spent some of his 36 months in the pandemic. Only 2 percent completed the period before 16 March 2020, and 30 percent were released on or after that date. Teaching stopped, so that men still enrolled lost courses they would otherwise have finished. Outside, work was scarce for a time, and courts and parole supervision did not run as usual. In the release file as a whole, 47 percent of men released in 2016 returned within 36 months, 50 percent in 2017, 46 percent in 2018, 43 percent in 2019, and 44 percent in 2020. This does not bias the lottery comparison, because men in both groups came from the same intakes and were released over the same years. It does limit what can be carried forward. The estimates for men released before and after the closure were alike (−5.5 and −4.1 points), but both are too imprecise to show whether the pandemic altered the effect of the program.

##### Implications for Policy

Federal Pell Grants, withdrawn from people in prison in 1994, became available to them again on 1 July 2023 under the FAFSA Simplification Act (2020), for students in approved programs. The regulations give corrections agencies a part in approving programs and in deciding whether they operate in the best interest of students, and allow recidivism to be among the outcomes considered (Pell Grants for Prison Education Programs, 2022). More programs will therefore be asked for a number. Our results suggest what could go wrong. If programs are judged by comparing their graduates with everyone else released, most will look effective, and the most selective will look best. A program that opened its doors to men with weaker preparation would be marked down for it.

There is a better way, and it costs very little. Where there are more eligible applicants than seats, someone has to decide who waits. Drawing lots is a fair way to decide, and a record of the draw is the beginning of an evaluation. Three things are needed: draw the numbers blind every time, including when the registrar is out; write down every number; and keep the list.

One small program cannot settle the question alone. To detect a true difference between 40 and 36 percent with 80 percent power would take about 2,300 men in each group. No program of this size will reach that, but a state agency could, by asking every college program with a waiting list to draw for seats and to keep the same simple log.

As to seats, this study offers no basis for expanding or closing college programs on the strength of their effect on return to custody, and none for a calculation of money saved. There are other reasons to offer college in prison, among them the credits themselves and what people do with them. We did not measure those.

##### Limitations

The first limit is size. With 121 men offered a seat, the interval is 20 points wide. The 3.9 should not be quoted without it.

… (the rest is in the original file)

## SJC-25-041R1\_response\_to\_reviewers.docx

[Open the file](output/SJC-25-041R1_response_to_reviewers.docx) · Word document, 44 KB

To: Judy Hall, Editor. From: Tunde Gonzalez. Revised title: “College Courses and Return to Custody: Evidence from Seat Lotteries in Two Pennsylvania Prisons.”

**1. The finding has changed.** From Fall 2015 to Spring 2019 the program filled most new seats by drawing numbers. The first version did not say so. I have rebuilt the paper on those draws. Of men offered a seat, 36 percent returned to custody within 36 months, against 40 percent of men not offered one: a difference of −3.9 points (95% CI \[−14.1, 6.3\]). The paper no longer says that college cuts returns by more than half. It says we cannot tell whether the offer of a seat lowered returns. You may want to reconsider whether it should lead the Summer issue.

**2. The version you reviewed had errors** (guideline 9.3). (a) It counted 958 releases after 30 June 2021 as if each had 36 months of records. (b) It counted brief returns on a court writ as returns to custody. (c) It counted 72 deaths in custody and releases to detainers as men who stayed out. (d) It treated 4,564 releases of 4,059 men as separate people. (e) It read an odds ratio of 0.42 as “58 percent less likely”; its own percentages were 26 against 45. (f) It declared no conflict of interest, although both authors worked for the program. (g) It offered the data on request, which our data agreement forbids. The largest problem was the comparison itself: 71 percent of the men who did not enroll had never applied.

**3. Please do not circulate the first version.** Counts of 10 or fewer people can be worked out from its Tables 1 and 4, which our agreement with the Department does not allow. Please ask the reviewers to delete their copies. The same rule limits what I can give Reviewer 3 (comment 3.2).

**4. The Department must have the complete article 30 days before it is public.** For 15 June that means 16 May at the latest. I plan to send it by 8 April, so that any comments arrive before copy locks on 8 May. I would need your decision and any changes to the text before then. The Department also had a summary of the old results in October 2025. I corrected that in writing on \[date\].

**5. Reviewers 1 and 2.** I have followed Reviewer 2: a participant is a man who enrolled, and the main comparison is by offer of a seat. Reasons are under E1.

**6. What I have declined.** Comments 1.1 to 1.6, 2.5, and 2.6, and part of 3.2. I ran the match asked for in 2.1 but do not agree that it settles the matter.

**7. The script** is in R. I cannot send the data to you, the checker, or Reviewer 2 (agreement, section 3.2), so the output to expect is set out at the foot of the script for checking against the paper. Two of the 16 drawn intakes are excluded because numbers were handed out in order of arrival. The log says so for one. For the other I found it in the numbers. Table 4 shows the result with both put back.

**8. Samuel.** His name and the order of authors are unchanged. He has not been authorized to see person-level data since December. His approval of this version is still to be confirmed, and the paper should not go to press without it.

#### Editor

Each comment is summarized in italics. “Where” gives the section or table of the revised manuscript. All differences are in percentage points, with 95 percent confidence intervals.

**E1** *Reviewers 1 and 2 disagree about who counts as a participant. Choose, say why, be consistent.*

I chose Reviewer 2’s definition: participation is enrollment. The main comparison goes one step further back, to the offer of a seat, because that is what the lottery assigned. Two reasons. Completing 12 credits takes time, a clean record, and persistence, and all three bear on return to custody whether or not the courses do anything. And there is no way to pick out, among men not offered a seat, those who would have finished, so completers have no fair comparison group. The definition is the same throughout. Completers are never the treated group in the lottery analysis. They appear as a contrast, to show what the old definition does to the estimate: in Figure 1 and the text about it, and in the Conclusion. One sentence in the Results also says how many men offered a seat earned 12 or more credits.

**Where:** Methods, “Offer and Enrollment”; Discussion, “What the Lottery Shows”; Figure 1; Conclusion.

**E2** *Use the room, especially in the methods. Keep to the limit.*

Done. The methods now say who applied, who was eligible, how numbers were drawn, who was left out at each step, and why. The paper is 6,991 words against a limit of 7,000, with five tables and one figure.

**Where:** “The Program and Its Seats”; Methods, “Who Was Compared With Whom”; Table 1.

**E3** *Practice Note required.*

Added: 146 words, boxed, after the abstract and keywords. It tells the reader that both authors have worked for the program.

**Where:** Practice Note.

**E4** *Abstract, Practice Note, and conclusion must say the same thing, and it must be quotable.*

All three now say: about 36 of every 100 men offered a seat returned within three years, against about 40 of every 100 not offered one; the gap could be chance; the truth could be from 14 fewer to 6 more. I would be content to hear that quoted in a budget hearing, provided the range is quoted too. The only other estimate is in the Conclusion, which says that the usual comparison would have given a figure about four times as large. The Practice Note tells readers not to promise savings on the strength of it, and not to close a program either.

**Where:** Abstract; Practice Note; Conclusion.

#### Reviewer 1

**1.1** *Keep completers as the treated group, perhaps with a higher threshold or certificates only.*

No, for the reasons under E1. I take the point about dilution. The offer estimate does include men who left early, because a prison that opens a seat gets those men too. To answer the concern about men who never took the seat, I also estimate the effect of enrolling among men who enrolled because they were offered a seat: −5.3 \[−19.2, 8.5\]. Of the 121 men offered a seat, 52 earned 12 or more credits. The number of certificate completers who returned is too small to report under our data agreement.

**Where:** Methods, “Offer and Enrollment”; Results, “Return to Custody”; Table 4.

**1.2** *Add total misconducts and custody level at release to the regression.*

No. Both are partly results of the program. Misconducts over the whole commitment include those after enrollment, and the Department scores custody level partly on program participation. Adjusting for them would remove some of any effect. I have done two other things that I hope a warden will find useful. Misconducts before the draw are in the adjusted model, which gives −3.8 \[−13.9, 6.3\]. And serious misconduct in the year after the first class is now an outcome: 12.4 percent of men offered a seat and 16.3 percent of those not offered one, a difference of −3.1 \[−10.4, 4.1\].

**Where:** Methods, “Analysis”; Results, “Return to Custody”; Table 4.

**1.3** *Control for type of release.*

No, for the same reason. Type of release is decided after the draw and could be affected by it: 90 percent of men offered a seat and 85 percent of the others were paroled (difference 4.5 \[−2.1, 11.2\]). The concern itself is right, since only men on parole can be returned for a technical violation. I have met it by reporting technical violations and new crimes separately.

**Where:** Methods, “Analysis”; Table 3.

**1.4** *Move up the credits table, use finer steps, say that more college means less recidivism.*

No. I have removed the table. To earn more credits a man needs time left to serve, a clear record, and the will to carry on, and each of those bears on what happens after release. The falling rates are what we would see if the courses did nothing and only the steadiest men stayed. The lottery assigned seats, not credits, so it cannot separate the two. Finer steps would also disclose small counts, as the old table already did.

**Where:** Discussion, “What the Lottery Shows”.

**1.5** *Retitle: “College Coursework Cuts Returns to Prison by More Than Half.”*

No. The results do not show it, and guideline 5.3 would not allow it. The title has changed to say what the evidence is.

**Where:** Title page.

**1.6** *Add a paragraph on dollars saved per student.*

No. A saving per student needs an established reduction in returns, and we do not have one. The interval includes an increase. We also have no cost data. The paper says plainly that it offers no basis for a calculation of money saved.

**Where:** Discussion, “Implications for Policy”.

**1.7** *The program description is thin.*

Agreed, and this comment mattered most: answering “How do men get in?” is what brought the lottery into the paper. A full section now covers eligibility, the interview, how seats are filled, who teaches, and what follows a write-up. A man found guilty of a Class 1 misconduct is removed for the term and may apply again after 12 clear months.

**Where:** “The Program and Its Seats”.

#### Reviewer 2

**2.1** *Enrolled men differ in motivation. A propensity score match would settle the matter.*

The first sentence is right, and it is why the analysis is now a lottery. I ran the match as asked, and it does not settle the matter. Matching all 294 enrolled men one to one gives −9.7 \[−19.6, 0.1\], little different from regression (−11.4). The largest standardized difference left after matching was 0.17. Matching can balance only what is recorded, and motivation is not. The program’s interview score comes closest to it. Adding that score among eligible applicants takes the estimate from −8.0 to −4.5 \[−11.9, 2.9\], near the lottery’s. The match is reported as one of seven estimates in Figure 1.

**Where:** Methods, “The Comparison Without a Lottery”; Results, “The Same Program Without the Lottery”; Figure 1.

**2.2** *Who is in the comparison group? Could they have enrolled?*

Mostly not, and I have changed it. Of the 2,905 men who did not enroll, 71 percent never applied, 13 percent applied but were never eligible, and 16 percent were eligible applicants. The comparison group is now men who applied, were found eligible, and drew a number in the same intake, but were not offered a seat.

**Where:** Methods, “Who Was Compared With Whom”; Table 1.

**2.3** *Define participation by enrollment.*

Done. See E1.

**Where:** Methods, “Offer and Enrollment”.

**2.4** *The LSI-R is not in the model. Deal with the missing values.*

Done. It should not have been left out: the scores were there for more than 90 percent of men, and omitting them flattered the program. In the comparison of enrolled men with all others, the estimate is −14.5 without the LSI-R and −11.4 with it. Missing scores there (261 men, 8.2 percent) are multiply imputed. In the lottery analysis 32 of 484 men lack a score, and I use the mean with a missing-score indicator.

**Where:** Methods, “Analysis” and “The Comparison Without a Lottery”; Table 4.

**2.5** *Table 1 should show a significance test for each baseline difference.*

No. When groups are formed by lot, differences between them are due to chance, so testing each one answers a question we already know the answer to. Table 2 gives standardized differences, which show how large each is. I report one joint test as a check on the draw (*p* = .35), and an adjusted estimate that takes the remaining differences into account (−3.8 \[−13.9, 6.3\]). The largest difference, in earlier misconducts, is given with its interval: −0.27 per man \[−0.53, −0.01\]. Adjusting for that alone gives −3.0 \[−13.1, 7.1\].

**Where:** Table 2; Results, “Were the Groups Alike?”.

**2.6** *Report observed power for every nonsignificant result.*

No. Observed power is a restatement of the *p* value, so a result that is not significant always shows low observed power. It cannot tell a true null from an underpowered test (Hoenig & Heisey, 2001, *The American Statistician, 55*, 19–24). The confidence intervals do what is wanted: they show which effects are still possible. I also report that a true difference of about 14.5 points would have been needed for 80 percent power, and that about 2,300 men in each group would be needed to detect 40 against 36 percent.

**Where:** Results, “How Firm Is the Result?”; Discussion, “Implications for Policy”.

**2.7** *Some men must have been released more than once.*

They were: 4,564 releases of 4,059 men. Each man now appears once, at his first release after his first lottery, so the problem does not arise. As a check on the comparison without a lottery (model without the LSI-R), using every release and clustering by man gives −14.1 \[−19.5, −8.7\], against −14.5 \[−20.0, −8.9\] with one release per man.

**Where:** Methods, “Who Was Compared With Whom” and “Analysis”.

**2.8** *Report absolute differences with confidence intervals.*

Done throughout. Odds ratios have been dropped.

**Where:** Abstract; Tables 3 and 4; Figure 1.

**2.9** *Separate new crimes from technical violations, and report rearrest. If the program works through behavior it should show in all three.*

Done. Technical violations 0.5 \[−8.3, 9.3\]; new crimes −4.4 \[−11.6, 2.8\]; first arrest in Pennsylvania −1.4 \[−10.3, 7.5\]. There is no consistent pattern, and none is clear of chance. The arrest file stops at a man’s first return, so this is arrest before any return, and the paper says so.

**Where:** Methods, “Outcomes”; Table 3.

#### Reviewer 3

**3.1** *Engage with the meta-analyses, including study quality, and say what the paper adds.*

Done. The section is rewritten around what the reviews say about design, why the 43 percent figure is so often misquoted, and what the update of that review reported. I have added Bozick et al. (2018) and Stickle and Schuster (2023). A short subsection states what this paper adds.

**Where:** Prior Research.

**3.2** *Add returns by race/ethnicity within each facility, with the number of men and the number returned in each cell, and discuss.*

Done in part. Table 5 gives men, returns, and percentages for White men and for Black, Hispanic, and other men combined, within each facility. I cannot give separate rows for Black, Hispanic, and other men. Several cells would be between 1 and 10, or could be found by subtraction, and our agreement with the Department does not allow either (section 5). For the same reason the lottery results by race are for both facilities together. The paper also covers access, including who was turned away as ineligible. In the 14 lotteries, 31 percent of applications from White men, 36 percent from Black men, and 36 percent from Hispanic men were denied; over all 26 intakes, 31, 31, and 34 percent. Most of the gap in the lotteries came from the diploma or GED rule, which 16 percent of applications from Black and Hispanic men failed, against 12 percent from White men. These rates leave out applicants with no release on file. The lottery differences are −4.2 \[−18.7, 10.2\] for White men and −3.5 \[−18.5, 11.6\] for the others, which gives no sign of a different effect but cannot rule one out.

**Where:** Table 5; Results, “Race and Ethnicity”; Discussion, “Returns, Race, and Access”.

**3.3** *The paper never mentions the pandemic.*

It does now: when teaching stopped, how much of the follow-up fell in the pandemic, how overall rates of return moved, and why the lottery comparison is not biased by it. Estimates for men released before and after 16 March 2020 are in Table 4.

**Where:** “The Program and Its Seats”; Table 4; Discussion, “The Pandemic”.

**3.4** *Follow the language policy.*

Done. “Inmate” and “offender” are gone, as is “ex-convict,” except in the titles of works cited.

**Where:** Throughout.

**3.5** *Write a real limitations section.*

Done. It covers the size of the study, draws run by hand by the program itself, the men who could not be analyzed, gaps in the outcome records, who the results apply to, men who got in later, and the fact that the analysis was chosen after an earlier one.

**Where:** Discussion, “Limitations”; Methods, “Choices Made After Seeing the Data”.

**3.6** *Connect to current policy, including Pell Grants.*

Done. The section covers the return of Pell eligibility in July 2023 and the part that corrections agencies play in approving programs. It argues that judging programs by their graduates will reward the most selective, and that drawing lots for scarce seats is a fair and cheap alternative.

**Where:** Discussion, “Implications for Policy”.
