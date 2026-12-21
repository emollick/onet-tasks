Anita,

The WW-17 image is corrected and on the January delivery grid. The RS-204F is filled in, with "Released by" left for you. The frame meets every RS-204 limit.

| Test | Result | Limit |
|---|---|---|
| Empirical line R², lowest band | 0.99998 | 0.995 |
| Control RMSE, 8 points | 0.13 m | 0.50 m |
| Check point RMSE | 0.18 m | 1.00 m |
| Largest check point residual | 0.24 m (C02) | 1.50 m |
| Spectra sites V1–V3, five bands each | 15 of 15 pass | 0.015 or 10% |

**Both field notes changed what I used:**
- **G06 is left out of the fit.** The vinyl had already moved when the frame was taken, and it sits 2.9 m northeast of its nail. With it in, control RMSE is 0.81 m, which fails.
- **T48 is left out in Green only.** Every pixel sampled on it is clipped, so Green is fitted to the other three tarps. All the wheat falls within the range those three cover. T48 is fine in the other four bands.

**For Omar, before he sets rates:**
- **Mask the white targets.** G05 and C01–C04 sit in the wheat, so leave out about 5 m around each. No crop pixels are clipped in any band.
- **Small offsets at the spectra sites.** V1 reads about 4% low and V3, in the N-rich strip, about 4% high, by nearly the same share in every band. NDVI at all three sites still agrees with Astrid's field spectra within 0.004.
- **Check the overlay on January.** The January 14 image wasn't in the folder, so I used the grid on the flight sheet and couldn't lay one over the other. A quick look at the canal and lane edges will confirm the match.

**For you, before you release it:**
- **V1 window:** V1 is 1.4 m from the south edge of the grid, so one row of its 5 x 5 check window falls just outside the delivered image. Using only the pixels inside changes the result by about 0.001, and it still passes.
- **Sign-off lines:** I entered Willie Patterson as "Corrected by", dated February 12. Please change either if that's not right.

All of this is in the remarks on the sheet, except the sign-off entries.

Files are in output/:
- WW17_20260211_SR_v1.tif
- WW17_20260211_RS-204F.xlsx
