All five files are ready, but two security incidents can't wait for Wednesday's read-through. Section 1 of the plan has the lockout commands and a notice Susan can send.

**Do tonight**
- **Former contractor's access:** Jerry Bryant's VPN key and a direct port to pbx1 still work. Someone used both in April and copied out about 1.7 GB from pbx1 and NAS1, which hold voicemail and recordings. I can't tell who it was or which files they took.
- **Toll fraud:** In March, outsiders placed 108 answered calls to the Caribbean, about 2,590 minutes, through one callback PIN and an open path in the dialplan. I had no April calls to check.
- **Deadline:** Exhibit C gives us 48 hours from finding this, so Earl Arnold needs the notice by 8:45 AM Wednesday, April 22. Zachary should copy the evidence, then lock out.

**For Gerald**
- **Three exceptions are needed:** the unencrypted carrier trunk, the paging gateway, and nine Windows 10 agent PCs. Earl must have the requests by noon Friday; the text is on page 4 of the plan.
- **Don't sign yet:** he needs all three approved in writing and the checks in section 5 done.

**For Yolanda**
- **What stops:** Nothing the practices use stops. The main loss is web browsing at positions 14 to 22, the Windows 10 seats. The full list is in section 4.
- **Your decision by Thursday:** I recommend moving the five Windows 11 training laptops to the seats that can't be upgraded, and upgrading the other four for free.

**For Zachary**
- **The Thursday 3:00 AM slot is required.** The switch needs that lead time to learn every phone before Sunday.
- **`<SECRET>` appears only in the switch file,** five values, all in Thursday's part.

**For Susan**
- **Patches to the doctor in Ireland fail until Sunday.** The workaround is in section 2.

**Testing**
- **Firewalls:** I replayed two weeks of your traffic through the `edge1` rules, and only the planned items were refused. The PBX host firewall passed its own allow and refuse checks.
- **Dialplan:** I checked it against all 4,720 March calls with a script, not on Asterisk.
- **Not tested:** the switch commands and IPv6. Zachary rehearses the port commands on a dead jack Thursday, and the Sunday switch and `edge1` loads undo themselves unless confirmed.

**My assumptions**
- I named Yolanda and Zachary as the people responsible in the exception requests, with July 31 end dates.
- I let the PBXs reach our mail relay in case the 911 alert uses it. Zachary confirms that Thursday.
