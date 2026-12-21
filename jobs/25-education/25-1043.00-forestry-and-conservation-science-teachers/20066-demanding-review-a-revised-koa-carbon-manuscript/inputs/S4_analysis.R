# JIF-2025-041  revision 1
# Koa carbon, planted vs natural stands
# Reproduces Tables 1-5. R 4.3.2
# last edit 2026-02-24 JS

library(readxl)
library(dplyr)
library(lme4)

harv   <- read.csv("S1_harvest_trees.csv")
stands <- read_excel("S2_stands_plots.xlsx", sheet = "Stands")
plots  <- read_excel("S2_stands_plots.xlsx", sheet = "Plots")
trees  <- read.csv("S3_tree_inventory.csv")

# ---- 1. biomass equation -------------------------------------------------
# two trees dropped after first review (used_in_fit = 0)
fitdat <- subset(harv, used_in_fit == 1)
m1  <- lm(log10(agb_dry_kg) ~ log10(dbh_cm), data = fitdat)
summary(m1)

b0  <- coef(m1)[[1]]
b1  <- coef(m1)[[2]]
see <- summary(m1)$sigma
CF  <- exp(see^2 / 2)          # correction factor added in R1
round(c(b0 = b0, b1 = b1, see = see, CF = CF), 4)

agb_kg <- function(d) CF * 10^(b0 + b1 * log10(d))

# ---- 2. tree to plot -----------------------------------------------------
plot_area_ha <- pi * 11.28^2 / 10000     # 0.04 ha

live <- trees %>%
  filter(status == "L") %>%
  mutate(agb = agb_kg(dbh_cm),
         ba  = pi * (dbh_cm / 200)^2)

pl <- live %>%
  group_by(plot_id) %>%
  summarise(stems_ha = n() / plot_area_ha,
            ba_ha    = sum(ba) / plot_area_ha,
            dbh_mean = mean(dbh_cm),
            agb_Mg   = sum(agb) / 1000 / plot_area_ha) %>%
  mutate(agc_Mg = agb_Mg * 0.47) %>%     # was 0.50 in first submission
  left_join(select(plots, plot_id, stand, elev_m, slope_deg), by = "plot_id") %>%
  left_join(select(stands, stand, origin, age_yr, rain_mm), by = "stand") %>%
  mutate(rate = agc_Mg / age_yr)

# ---- 3. stand table (Tables 1 and 3) -------------------------------------
pl %>%
  group_by(origin, stand) %>%
  summarise(across(c(age_yr, stems_ha, ba_ha, dbh_mean, agc_Mg, rate), mean),
            sd_rate = sd(rate))

# ---- 4. origin effect (Table 4) ------------------------------------------
pl$origin <- factor(pl$origin, levels = c("planted", "natural"))
summary(lm(agc_Mg ~ origin, data = pl))
m2 <- lm(rate ~ origin, data = pl)
m3 <- lm(rate ~ origin + elev_m + rain_mm, data = pl)
summary(m2); summary(m3)
anova(m2, m3)

# reviewer 1 asked for this
m4 <- lmer(rate ~ origin + (1 | stand), data = pl)
VarCorr(m4)      # stand variance = 0, boundary (singular) fit -> keep m2

# ---- 5. rates for Table 5 ------------------------------------------------
pl %>%
  group_by(origin) %>%
  summarise(n = n(), mean = mean(rate), se = sd(rate) / sqrt(n())) %>%
  mutate(co2e = mean * 44 / 12)

# ---- figures -------------------------------------------------------------
plot(agb_dry_kg ~ dbh_cm, data = fitdat, log = "xy",
     xlab = "DBH (cm)", ylab = "AGB (kg)")
curve(agb_kg(x), add = TRUE)
plot(agc_Mg ~ age_yr, data = pl, pch = ifelse(pl$origin == "natural", 19, 1))
boxplot(rate ~ origin, data = pl)
