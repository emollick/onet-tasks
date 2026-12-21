# REUS2026_weighting.R
# Residential End-Use & Storm Readiness Survey 2026
# H. Romero, Customer Research & Load Analytics
# 2026-06-02  first full run
# 2026-06-03  rerun after QC recodes from field (9 cases to 2.90); topline run
#
# in : REUS2026_case_file.csv   one row per released case
# out: wt_base, wt_final        written back to the same file
# base R only, no packages

options(stringsAsFactors = FALSE)
d <- read.csv("REUS2026_case_file.csv", colClasses = "character")

# ---- 0. constants -----------------------------------------------------------
# frame counts, selection memo of 2026-01-20, table 2
Nh <- c("A-SF" = 37412, "A-MF" = 19866, "B-SF" = 33958, "B-MF" = 10247,
        "C-SF" = 19574, "C-MF" = 6183,  "D-SF" = 15021, "D-MF" = 5338)

# ACS 2020-2024 5-yr, occupied housing units, service territory
# (see tracker, sheet "Raking targets")
tgt <- list(
  area   = c(A = 60310, B = 45690, C = 26610, D = 19220),
  dwell  = c(SF = 103310, MF = 48520),
  ten_rk = c(O = 76220, R = 75610),
  age_rk = c("1" = 29610, "2" = 50860, "3" = 28850, "4" = 42510))
HH <- 151830

# ---- 1. status --------------------------------------------------------------
d$resp  <- d$disp_final %in% c("1.1", "1.2")
d$inel  <- d$disp_final %in% c("4.5", "4.6", "4.9")

# ---- 2. base weight ---------------------------------------------------------
nh <- table(d$stratum)                        # released cases, Releases 1 and 2
d$wt_base <- as.numeric(Nh[d$stratum]) / as.numeric(nh[d$stratum])

# ---- 3. nonresponse ---------------------------------------------------------
d$cell <- paste(d$stratum, d$kwh_tercile, sep = "-")
num <- tapply(d$wt_base * (!d$inel), d$cell, sum)
den <- tapply(d$wt_base * d$resp,    d$cell, sum)
stopifnot(min(tapply(d$resp, d$cell, sum)) >= 30)
d$wt_nr <- d$wt_base * as.numeric((num / den)[d$cell])

# ---- 4. fill the raking variables --------------------------------------------
r <- d[d$resp, ]
r$ten_rk <- ifelse(r$q03_tenure == "1", "O",
            ifelse(r$q03_tenure %in% c("2", "3"), "R",
            ifelse(r$dwell == "SF", "O", "R")))
r$age_rk <- ifelse(r$q31_agehh %in% c("1", "2", "3", "4"), r$q31_agehh, NA)
for (t in c("O", "R")) {
  tab  <- table(r$age_rk[r$ten_rk == t])
  r$age_rk[r$ten_rk == t & is.na(r$age_rk)] <- names(tab)[which.max(tab)]
}

# ---- 5. rake ----------------------------------------------------------------
w <- r$wt_nr
for (pass in 1:200) {
  w0 <- w
  for (v in names(tgt)) {
    cur <- tapply(w, r[[v]], sum)
    w   <- w * as.numeric((tgt[[v]][names(cur)] / cur)[r[[v]]])
  }
  if (max(abs(w / w0 - 1)) < 1e-8) break
}
cat("raking passes:", pass, "\n")

# ---- 6. trim ----------------------------------------------------------------
cap <- 2.5 * median(w)
cat("cap:", round(cap, 2), " cut:", sum(w > cap), "\n")
w <- pmin(w, cap)
w <- w * HH / sum(w)

# ---- 7. summary and write ---------------------------------------------------
cat("n:", length(w), " sum:", round(sum(w)), " 1+CV2:",
    round(length(w) * sum(w^2) / sum(w)^2, 3), "\n")
d$wt_final <- NA
d$wt_final[d$resp] <- round(w, 4)
d$wt_base <- round(d$wt_base, 6)
write.csv(d[, !(names(d) %in% c("resp", "inel", "cell", "wt_nr"))],
          "REUS2026_case_file.csv", row.names = FALSE, na = "")

# raking passes: 14
# cap: 167.69  cut: 17
# n: 2024  sum: 151830  1+CV2: 1.175
