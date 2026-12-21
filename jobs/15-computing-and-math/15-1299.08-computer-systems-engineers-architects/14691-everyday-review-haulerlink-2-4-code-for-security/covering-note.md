Julia,

The SEC-04 report is done, and the decision is **Do not release** for 2.4.0-rc2. There are 13 findings: 2 Critical, 5 High, 2 Medium and 4 Low. The seven Critical and High ones must be fixed first.

**For Scott on Friday:** 10/22 is possible but not confirmed. It holds if Miguel has all seven fixes in by Tuesday 10/20 and they pass review on Wednesday 10/21. Only the webhook fix is sizable. If it runs late, 2.4.0 can ship with webhooks switched off, and the report says how.

**What can wait:** The two Medium findings and three of the Low ones are dated 11/12, for 2.4.1. The fourth Low is closed by one of the Friday fixes.

**The scan:** Four of its 16 results are real, including just one of the five SQL warnings. It missed five of the seven must-fix problems.

**What I need:**
1. **Can Miguel check the live 2.3.6 system today?** Three of the worst problems don't look new in 2.4: guessable password reset links, unsigned ticket uploads, and the photo page handing out server files. If 2.3.6 has them, customers are exposed now and it shouldn't wait for 10/22. Section 2 says what to look for.
2. **Can Miguel send the customer web pages and the webhook wrapper script by Friday?** SEC-04 covers all source, and these weren't in the package.
3. **Where will the fixes be checked on 10/21?** If the test server isn't back, a working copy on Miguel's PC will do.

**How it was tested:** I ran the five files on a bench copy with made-up data. The attacks for all seven must-fix findings worked there, and failed once the corrected code was in. That machine didn't have Flask (the web framework) or the PDF program, so a small stand-in took Flask's place. Miguel should still run the checks listed under each finding on a real copy.

The report explains how to break into our own product, so please keep it in the Engineering folder. Page 1 is all Scott and the help desk need.

The report is in output/:
- HaulerLink_2.4.0-rc2_SEC-04_Security_Review.docx
