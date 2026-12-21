# STEADY trial - analysis for revised manuscript CBHR-2026-0417.R1
# R 4.5.1; sandwich 3.1-1, lmtest 0.9-40, lme4 1.1-37, mice 3.18.0
# last run 2026-10-06

library(sandwich); library(lmtest); library(lme4); library(mice)

dat <- read.csv("STEADY_student_level_data.csv", na.strings = "")
dat$arm <- relevel(factor(dat$arm), ref = "UC")

# check totals against items
stopifnot(all(rowSums(dat[paste0("phq", 1:9, "_b")]) == dat$phq_total_b))
i8 <- !is.na(dat$phq_total_8)
stopifnot(all(rowSums(dat[i8, paste0("phq", 1:9, "_8")]) == dat$phq_total_8[i8]))

## ---- analysis sample (mITT) --------------------------------------------
mitt <- subset(dat, began == 1)
m8   <- subset(mitt, !is.na(phq_total_8))     # 176 STEADY, 213 UC
m20  <- subset(mitt, !is.na(phq_total_20))    # 162 STEADY, 195 UC

crse <- function(fit, cl) {
  V <- vcovCL(fit, cluster = cl, type = "HC0", cadjust = FALSE)
  ct <- coeftest(fit, vcov. = V, df = Inf)
  cbind(ct, confint(ct))
}

## ---- original submission, for the response letter ----------------------
f0 <- lm(phq_total_8 ~ arm + phq_total_b, data = m8)
summary(f0); confint(f0)

## ---- primary model, Table 3 --------------------------------------------
f1 <- lm(phq_total_8 ~ arm + phq_total_b + contacts_wk8, data = m8)
crse(f1, m8$center)

sdp <- with(m8, sqrt(((sum(arm == "STEADY") - 1) * var(phq_total_8[arm == "STEADY"]) +
                      (sum(arm == "UC") - 1) * var(phq_total_8[arm == "UC"])) / (nrow(m8) - 2)))
abs(coef(f1)["armSTEADY"]) / sdp              # d

# ICC, week 8
v <- as.data.frame(VarCorr(lmer(phq_total_8 ~ arm + (1 | center), data = m8)))$vcov
v[1] / sum(v)

# response, remission
with(m8, table(arm, phq_total_8 <= phq_total_b / 2))
with(m8, table(arm, phq_total_8 < 5))

## ---- sensitivity, Table S4 ---------------------------------------------
crse(lm(phq_total_8 ~ arm + contacts_wk8, data = m8), m8$center)
crse(lm(phq_total_8 ~ arm + phq_total_b + contacts_wk8 + age + I(gender == "woman") +
          antidep_b + prior_counseling, data = m8), m8$center)

imp <- mice(mitt[c("phq_total_8", "arm", "phq_total_b", "contacts_wk8")],
            m = 50, method = "norm", seed = 2207, printFlag = FALSE)
est <- sapply(1:50, function(k) {
  ck <- complete(imp, k)
  fk <- lm(phq_total_8 ~ arm + phq_total_b + contacts_wk8, data = ck)
  Vk <- vcovCL(fk, cluster = mitt$center, type = "HC0", cadjust = FALSE)
  c(coef(fk)["armSTEADY"], Vk["armSTEADY", "armSTEADY"])
})
q  <- mean(est[1, ]); tv <- mean(est[2, ]) + (1 + 1/50) * var(est[1, ])
c(est = q, se = sqrt(tv), lo = q - 1.96 * sqrt(tv), hi = q + 1.96 * sqrt(tv))

## ---- week 20, Table S5 and maintenance ---------------------------------
crse(lm(phq_total_20 ~ arm + phq_total_b + contacts_wk8, data = m20), m20$center)
both <- subset(m8, !is.na(phq_total_20))
by(both, both$arm, function(x) t.test(x$phq_total_20, x$phq_total_8, paired = TRUE))

## ---- mediation, Table 4 ------------------------------------------------
crse(lm(bads_8 ~ arm + bads_b + phq_total_b + contacts_wk8, data = m8), m8$center)
crse(lm(phq_total_8 ~ arm + bads_8 + bads_b + phq_total_b + contacts_wk8, data = m8), m8$center)
set.seed(41)
ab <- replicate(5000, {
  b <- m8[sample(nrow(m8), replace = TRUE), ]
  coef(lm(bads_8 ~ arm + bads_b + phq_total_b + contacts_wk8, data = b))["armSTEADY"] *
  coef(lm(phq_total_8 ~ arm + bads_8 + bads_b + phq_total_b + contacts_wk8, data = b))["bads_8"]
})
quantile(ab, c(.025, .975))
