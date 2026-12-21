Tammy,

My recommendation is **not yet**: keep doors 1 to 12 on 5.2.4 this weekend. The completed workbook opens on the Summary tab for Pamela.

Of the 26 cases, 19 pass, 6 fail and 1 was not run. Five of the six failures are P1 cases. TC-26, the 5,000-event buffer test, was not run because the event generator is at Lathrop until June 22.

**Two faults would each stop the release on their own:**
- **DEF-240, an unwashed crate can ship.** If a load is short and also carries a hold crate, the light shows amber instead of red, the horn stays off and the shipment goes out.
- **DEF-241, 2026 crates get the wrong serial number.** All ten in the test were recorded wrong, on a green light.

**Three more are Sev 2:**
- **DEF-236:** slow inbound pallets are still read as outbound. This fix did not work, so I reopened it.
- **DEF-239:** crates read at exactly the -62.0 dBm limit are dropped from the shipment.
- **DEF-242:** loads stored during a CrateHub outage get the time the link came back, not the time they left.

There is also a Sev 3 (DEF-238): the time zone offset is an hour off. The other three rc2 fixes, DEF-231, DEF-234 and DEF-235, passed and are closed.

**Two questions for Tuan:**
1. Does 5.2.4 record the 2026 crates correctly? This test did not cover it, and those crates may already be moving through doors 1 to 12.
2. Does the wash-hold check use the same shortened serial? If so, a 2026 crate on hold could pass on green. No 2026 crate in the test was on hold, so we don't know.

**Two gaps in the script to close before the next build:** a hold crate on an over-count load, and a hold crate while CrateHub is down. Neither has been tested.

I dated the new defects June 11. "Results entered by", the date entered and the sign-off lines are blank for the people signing. I also changed the Summary tab to print in portrait so it reads better on paper.

Files are in output/:
- TS-DD-014_rev6_DockLine_5.3.0-rc2_results.xlsx
