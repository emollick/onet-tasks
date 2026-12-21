Gloria,

All four files for request 2026-014 are ready. Every TACACS+ hash matches its credential sheet. I could not run `tac_plus -P` on the new file, because the program isn't on this machine. Leticia runs that check at step 0.2, before loading the file.

**The credential sheets are not on the vault share yet.** I can't reach it from here, so please move that PDF yourself. `tac_plus.conf` shows the shared keys in clear, so I'd send it the same way. Print the sheets single-sided so no one gets another person's page on the back.

**Break-glass passwords change at five sites:**

| Site | New envelope | Reason (section 6.2) |
|---|---|---|
| WTP | BG-20-05 | Stephens had the old one out |
| BPS-1 | BG-31-05 | Carr had it out |
| BPS-3 | BG-33-04 | 371 days old on June 30 |
| TNK-1 | BG-41-06 | Simmons had it out |
| TNK-2 | BG-42-05 | Carr had it out |

OPS, BPS-2, TNK-3 and RWI stay as they are. At the five sites, the cabinet copy won't work until you swap it.

**Results of the standard you might not expect**
- **Albert Begay** gets new passwords because his will be 378 days old, not because his role changes. He also comes off the OPS radio.
- **Yuki Gilbert's** access ends June 30, 2027, under the 12-month limit, although the contract runs to 2028.
- **Closed shared logins are still on devices.** `corrigan` is on five switches with full privileges. `fieldtech2` is on one router, one switch and two radios. The list removes them, along with Carr's local login on TNK-2-RTR-1, his radio accounts and Stephens's radio accounts.

**For the window**
- **Envelopes:** have the current ones ready for all sites except WTP and RWI. Radio changes must be made as `wfadmin`, so OPS, BPS-2 and TNK-3 get opened and resealed with the same password.
- **Loading the file:** it has to go first. Leticia's present role can't change local accounts. She also needs her own login to the server, wf-aaa1.
- **Access at 18:00:** Carr, Corrigan and the Corrigan poller lose TACACS+ access when the file loads, not at midnight. Pataskala's logins work from then too, so hold their sheets until July 1 if you don't want early access.
- **Closing tests I added:** TACACS+ stops briefly so you can try each new break-glass password before sealing it. You also check whether the server log recorded any of them in clear.

The device order follows your register. In the register, I entered you as issuer of rev 12, as on earlier revisions. It describes the network as it should be at close, so if a step is skipped, correct it before you issue it.

Files are in /work/output:
- tac_plus.conf
- Local_Account_Change_List_2026-014.xlsx
- WF-OT-07B_Access_Register_rev12.xlsx
- VAULT_SHARE_ONLY/Credential_Sheets_2026-014.pdf
