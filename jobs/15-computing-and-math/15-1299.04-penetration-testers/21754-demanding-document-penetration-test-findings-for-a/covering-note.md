Susan,

The register and the cover note are done. Please hold the register until you've made two calls.

**1. Phone Paul Long and Thuy Kaplan today.** Someone signed in to the production wire console as svc_wirefeed on Fri 7 Aug at 20:47 and Sun 9 Aug at 02:21, and exported 214 wire templates at 02:39. Our activity log has no record of it, and Caleb had already handed back his loaner. The address had passed to a shared desk in Melville. Ashley took the entries for Caleb's, and the SOC closed the alerts as ours. The console log starts overwriting these entries on **Fri 21 Aug at 20:47**, so it needs saving first.

**2. Tell the Privacy Office and Thuy about client data.** The "test data" Ashley opened on 10 Aug is an unmasked production extract. It has 48,211 rows with names and Social Security numbers, and every signed-in user can read it. Our 24-hour notice is a week late.

**The register** has 11 findings: one Critical, seven High and three Medium. All 20 leads are accounted for. Where it differs from the notes or from what owners have said:
- **Portal:** the fix is not verified, though Ama has told the business and Malia that it is. The retest ran while the portal was down.
- **"Production database breach":** this was the UAT database. Its default login still works.
- **"Domain admin":** the account is local administrator on workstations only.
- **SMB signing:** it affects 22 servers, not 31.
- **Telnet on the UPS cards:** last year's risk acceptance ended on 30 June, so this is open again.
- **Closed last year, now back:** PT25-03 (passwords in scripts) and PT25-06 (SMB signing).

**You need to decide** on the portal retest, the UPS risk, what to tell Palisade (we tested their site out of scope), and who gets which sheets on Friday. My recommendations are in the cover note.

**Choices I made:**
- The register doesn't name the Melville workstation, because system owners will see their rows. Only the cover note names it.
- I moved five severities by one band, with the reasons in the register.
- Both files give the position at 18 August.

Keep the evidence pack and Caleb's notes inside the team: they show passwords, and the pack also shows partial client records. I retested nothing, signed in to nothing and contacted nobody.

Files are in output/:
- PT-2026-07_findings_register.xlsx
- PT-2026-07_cover_note.docx
