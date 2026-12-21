# SW-2026-118.R1  analysis script
library(lme4)
wq <- read.csv("water_quality.csv", stringsAsFactors = FALSE)
wq$tp_qual[is.na(wq$tp_qual)] <- ""
wq$date   <- as.Date(wq$date)
wq$period <- factor(ifelse(wq$date < as.Date("2023-07-01"), "Before", "After"), levels = c("Before", "After"))
wq$type   <- factor(ifelse(wq$basin == "PB", "Converted", "Control"), levels = c("Control", "Converted"))
wq$tp     <- ifelse(wq$tp_qual == "U", wq$tp / 2, wq$tp)

d <- subset(wq, basin != "BB" & excluded_r1 == 0)

# Table 2
for (v in c("tn", "nh4_n", "nox_n", "tp")) {
  m  <- lmer(log(d[[v]]) ~ period * type + (1 | station), data = d)
  b  <- fixef(m)["periodAfter:typeConverted"]
  se <- sqrt(diag(as.matrix(vcov(m))))["periodAfter:typeConverted"]
  cat(v, round(100 * (exp(c(b, b - 1.96 * se, b + 1.96 * se)) - 1), 1), "\n")
}

# isotopes
iso <- read.csv("isotopes.csv")
iso$period <- ifelse(as.Date(iso$date) < as.Date("2023-07-01"), "Before", "After")
iso$f <- (iso$d15N_air - 3) / (12 - 3)
print(aggregate(cbind(d15N_air, f) ~ period, iso, mean))
print(t.test(d15N_air ~ period, iso))

# loads, t N / yr
q  <- read.csv("discharge_rain.csv")
q$period <- ifelse(q$month < "2023-07", "Before", "After")
cm <- tapply(d$tn[d$basin == "PB"], d$period[d$basin == "PB"], mean)
qm <- tapply(q$mean_discharge_m3s, q$period, mean)
load <- cm[c("Before", "After")] * qm[c("Before", "After")] * 31.536
print(load); print(load["Before"] - load["After"])
print(1000 * (load["Before"] - load["After"]) / 3100)            # kg per parcel
print(1000 * (load["Before"] - load["After"]) / 3100 * 120000 / 1000)  # county, t
