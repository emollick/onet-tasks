Anita, both files are ready for your approval: the procedure (21 pages) and the test matrix, which has 256 test pairs.

**Sites**

| Build | Sites | Why |
|---|---|---|
| STD | S16 Los Banos | New site |
| STD | S14 Livermore, S15 Redwood City | Never tested |
| LNG | S09 Gilroy | Firewall replaced in May |
| LNG | S06 Hayward | Oldest test date among eligible sites |

S12 Salinas has the oldest LNG date but is closed for canopy work, so it goes to the next cycle.

**Schedule**

| Dates | Where |
|---|---|
| Wed 12, Thu 13, Fri 14 Aug | S16, S09, S14 |
| Mon 17 to Thu 20 Aug, nights | HQ, with rerun time on Thursday |
| Mon 24, Tue 25 Aug | S15, S06 |
| Wed 26 Aug | Site reserve, ends 13:30 |

No site day follows an HQ night. For Friday's notice, use Appendix C or the "Windows" sheet. They list the dates, source addresses and targets.

**For you to do**
1. **Fill in the approval.** The approval line is blank. The effective date and the v2.0 date say "On approval".
2. **Confirm Jin doesn't administer any CDE system.** The standard requires it, and you only mentioned firewalls and switches. Jin has an admin account on jump01, so John may ask.
3. **Be ready for a question on changes since February.** The standard requires a segmentation test after each change to the controls. The files show several changes between April and June and no test after them. This test covers them all, but late.
4. **Create the evidence vault folder** by Tue 11 Aug. I didn't have its path.

**Deadlines for Jin**
- **Port-scan exemption:** the change ticket should go in on Fri 7 Aug, and no later than 09:30 on Mon 10 Aug. It must run until 13:30 on 26 Aug. Without it, the firewall will block Jin's laptop and the results won't count.
- **CDE listeners:** Infrastructure must have the four test VMs on by noon on Tue 11 Aug, because the first site visit needs them.

**Not yet proven:** I had none of the test tools or your network here. I checked the command file with stand-in tools, and its targets and ports matched all 256 rows. Jin runs a bench test on 10 Aug and a listener check on 11 Aug before any live traffic.

**Assumptions**
- The two test laptops run Linux.
- The SIEM accepts Splunk-style searches.
- Jin can't reach the listeners from a site, so those captures start the afternoon before.

Files are in output/:
- SEC-TP-07_v2.0.docx
- SEC-TP-07_test_matrix_2026H2.xlsx
