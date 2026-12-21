Dear Mr. Knight,

The deviation register, the change scripts and the memorandum to the Board are ready. The review found 75 deviations. On this plan 64 are corrected by November 5, 3 are covered by waivers in force, and 8 must wait and need new waivers.

I ran all 27 scripts in order on Justin's UAT copy, and the back-outs in reverse. I also ran every job in the interface inventory under its own login, before and after, and the only differences were intended ones. Nothing has been run on production. The run times are calculated from Justin's measurements, not rehearsed at full size.

**Most urgent**
- **Scan numbers:** 96.5% are used, and at last season's pace they run out about December 25, inside the freeze. After that no box could be scanned. This correction comes first on October 24 and must not be left out.
- **Waivers:** four that the waiver register still shows as approved no longer protect us: W-011, W-016, W-021 and W-023.
- **Logger readings:** there is no storage for them after November 30. This is not a deviation, but script 09 corrects it.

**Still open when the auditors come**
- **Invoice lines and exchange rates:** these are the two critical items. Following the rule as written would stop some invoices from posting and would distort the peso rate by about 20%.
- **Waivers needed:** Ms. Salazar's decision on the eight requests is needed by November 6.

**What I need from others**
1. **Patrick Ford** must start the application release by October 15 to make November 5. He should also test the application and portal on the UAT copy by October 21. I assumed they need no change for October 24.
2. **Finance** must confirm or clear six customers marked "on hold" with a small "y" by October 30. The system ignores that mark today. If nobody answers, their orders stop on November 5.
3. **Folake Owens** must make a one-line change to the waybill import by October 23.
4. **Jacob Richards** is away October 19 to 30, so his change is set for November 4. Please tell him before he leaves.
5. **Carmen Gordon** should know that from October 19 an invoice that cannot be posted stops that night's run instead of being skipped.
6. **Justin** should confirm how long restoring the 22:15 snapshot takes, and that it uses no space on the data volume.

The outage work comes to 107 of the 120 minutes. If it runs late, two scripts can be left out; their latest start times are in the register's run plan.

Files are in output/:
- stemline_DBS-100_deviation_register.xlsx
- CAB_memorandum_stemline.docx
- scripts/ (27 scripts, with back-outs in scripts/backout/)
