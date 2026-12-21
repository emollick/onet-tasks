Deborah,

The completed template and the marked-up captures are ready. **Build 0.9.4 is rejected under spec 8.2.** It has nine open S1 findings, where the gate allows none, and eleven open S2, where it allows three. There is also one S3.

**The worst finding:** the build named the wrong winner in your own test match. Cash Rep rounds up, so QA-1 drew level with QA-2 and won on the tie-break. Scored correctly, QA-2 wins 22 to 21 (DR-06).

**Getting candidate 2 through**
- Close DR-01 to DR-09 (all S1), then DR-10 to DR-17.
- That leaves only the three performance findings, DR-18 to DR-20. The gate allows three open S2, provided nothing new turns up. They must still close before release.

**Your five known issues** (not in the counts)
- KI-44, KI-52 and KI-55: build as planned.
- **KI-41: change.** Keep the Order tray at 100% and collapse chat to a tab.
- **KI-47: change.** Return the player to the same Dive with the choice still open. Surfacing the diver automatically would be a new S1.

**Before your team starts**
- **Two findings start with Lawrence.** The slow card flip (DR-21) and the late Air warning (DR-11) are wrong values in the data file. Aisha's part follows, with numbers: a 0.6 s flip and a 0.6 s lead-in.
- **The discard picker is new work.** DR-04 needs a screen that doesn't exist yet. Joe goes first, and the layout notes for Ngozi are on the SC-02 page.
- **I filled one gap in the spec.** If the turn timer runs out with that picker open, the newest sponges go first.
- **The Grader (DR-10) is S2 on its card text alone.** Nobody hired it in the match. If the code also limits it to once per game, it becomes S1.
- **Some retests need a set card order.** They assume you can stack a deck in a test build.

Work the Docks is marked Not tested because nobody used it. Where a Pass line was only partly shown, the note says what is missing. The Sign-off sheet lists what the next evidence pack should show.

On the captures, solid marks are Ngozi's to build and dashed marks wait on someone else first. Each page also shows the screen corrected. The Sign-off sheet carries Friday's date, August 21.

Files are in output/:
- BD-QA-07_design_review_b0.9.4.xlsx
- SPONGE_DOCKS_b0.9.4_captures_marked_up.pdf
