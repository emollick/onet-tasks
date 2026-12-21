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
# Figure 1       | Lottery: offered a seat                                            | -3.9 [-14.1, 6.3]  p = 0.451
# Response 2.4   | Enrolled v. all other men, LSI-R left out                          | -14.5 [-20.0, -8.9]  p < .001
# Response 2.7   | Enrolled v. others, every release, clustered by man                | -14.1 [-19.5, -8.7]  p < .001
# Results        | Return per 10 interview points, eligible men never enrolled (points) | -6.8 [-11.2, -2.4]  p = 0.002
#
# == TABLE 5. RETURNS BY RACE/ETHNICITY (returned / men / percent)
# Table 5        | Facility N, White, enrolled                                        | 34 / 93 / 36.6
# Table 5        | Facility N, White, did not enroll                                  | 431 / 888 / 48.5
# Table 5        | Facility N, Black/Hispanic/other, enrolled                         | 21 / 70 / 30.0
# Table 5        | Facility N, Black/Hispanic/other, did not enroll                   | 345 / 757 / 45.6
# Table 5        | Facility S, White, enrolled                                        | 19 / 70 / 27.1
# Table 5        | Facility S, White, did not enroll                                  | 315 / 679 / 46.4
# Table 5        | Facility S, Black/Hispanic/other, enrolled                         | 21 / 61 / 34.4
# Table 5        | Facility S, Black/Hispanic/other, did not enroll                   | 277 / 581 / 47.7
# Table 5        | Lottery, White, offered                                            | 24 / 66 / 36.4
# Table 5        | Lottery, White, not offered                                        | 77 / 190 / 40.5
# Table 5        |   difference, adjusted for intake                                  | -4.2 [-18.7, 10.2]  p = 0.565
# Table 5        | Lottery, Black/Hispanic/other, offered                             | 20 / 55 / 36.4
# Table 5        | Lottery, Black/Hispanic/other, not offered                         | 67 / 173 / 38.7
# Table 5        |   difference, adjusted for intake                                  | -3.5 [-18.5, 11.6]  p = 0.652
# Results        |   second minus first (difference of differences)                   | 0.8 [-20.0, 21.6]  p = 0.942
# Check only     | First release on present sentence: men White / Black / Hispanic    | 2,011 / 1,214 / 410
# Results        |   % who applied before release                                     | 34 / 36 / 34
# Results        |   % who enrolled before release                                    | 10 / 9 / 8
# Results        | % of applications denied, White / Black / Hispanic, 14 lotteries   | 31 / 36 / 36
# Results        | % of applications denied, White / Black / Hispanic, all 26 intakes | 31 / 31 / 34
# Results        | % with no diploma or GED, White / Black and Hispanic, 14 lotteries | 12 / 16
#
# == PANDEMIC
# Methods        | Analyzed men released 16 March 2020 or later: number, %            | 147 30
# Methods        | Analyzed men with 36 months wholly before 16 March 2020: number, % | 12 2
# Discussion     | Percent returned within 36 months, all releases of 2016 / 17 / 18 / 19 / 20 | 47 / 50 / 46 / 43 / 44
#
# == SUBMITTED VERSION (response, page 1)
# Response       | Submitted Table 2 reproduced: returned, participants / comparison  | 46 / 1,987
# Response       |   men in participant / comparison group (releases)                 | 179 / 4,385
# Response       | Releases / men                                                     | 4,564 / 4,059
# Response       | Releases after 30 June 2021                                        | 958
# Check only     | Writ holds in file                                                 | 57
# Response       | Deaths in custody and detainer releases counted as successes       | 72
#
# Done. R version 4.3.3 (2024-02-29)
