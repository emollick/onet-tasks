Good morning Maxine,

Library v3.5 and the Navigator layer for IR-2026-014 are ready for Jean's team. The case gave us 15 new rows (TTP-0062 to TTP-0076) and 16 sightings on rows we already had. The layer has 29 techniques.

**New techniques (6)**
- Device code sign-in (TTP-0063)
- Consent to a malicious cloud app (TTP-0065)
- Certificate abuse to become a service account (TTP-0067)
- Firewall rules that silence the EDR agent (TTP-0068)
- VS Code tunnel (TTP-0069)
- ESXi virtual machine discovery (TTP-0074)

**New procedures (9)**
- Help desk impersonation over Teams (TTP-0062)
- Quick Assist (TTP-0064)
- Tools pulled down through the implant (TTP-0066)
- Veeam password theft (TTP-0070)
- AzCopy upload to Azure (TTP-0071)
- Veeam backup deletion (TTP-0072)
- SSH to ESXi with Plink (TTP-0073)
- ESXi snapshot removal (TTP-0075)
- Forced shutdown of virtual machines (TTP-0076)

**For Jin, before Thursday if possible**
- **Mailbox access after containment:** the malicious app was still reading the user's mailbox at 13:02 UTC on April 17. That was 11 hours after containment and 90 minutes after the password reset. It was disabled at 13:20.
- **Other members:** the app is not on the list of items blocked across all members. It is worth checking their tenants for "Mail Archive Sync", AppId 7b1e44c2-90d3-4f6a-8f5b-1c2ad0e7f9b4.

**Judgement calls you may want to check**
- **Teams call:** I did not count it as a sighting of the phone-call row (TTP-0057). That row is about desk or mobile calls, and the user had none.
- **Forced VM shutdown:** I used T1489 (Service Stop). T1529 also fits. Switching would make it a new technique and change its colour in the layer.
- **EDR firewall rules:** I used T1562.006 rather than T1562.004, because the aim was to stop the agent reporting.
- **No encryption row:** nothing was encrypted, so I did not add one.

**For Jean**
- The certificate events (4886/4887) do not show the name that was requested. Jin added it from the CA database, so a rule on those events alone will not work. TTP-0067 explains what to use instead.

**Format notes**
- I added ESXi to the layer's platform filter. November's filter would have hidden the ESXi techniques.
- Dates are in UTC, so the last evening's work shows as April 17.
- The change log calls the ESXi log "auth_shell.log", to keep the host name out.
- I checked the layer's structure against November's, but I could not open it in Navigator here. Please load it once before 1:00.

Files are in output/:
- TTP_Library_v3.5.xlsx
- IR-2026-014_layer.json

Nathan
