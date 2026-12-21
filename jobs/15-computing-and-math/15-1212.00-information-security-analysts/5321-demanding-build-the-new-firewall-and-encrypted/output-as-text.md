# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## cutover.xlsx

[Open the file](output/cutover.xlsx) · Excel workbook, 24 KB

**Sheet: Old rules**

| Old ASA rules and what happens to each |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| 63 permit and deny lines: 18 kept, 18 changed, 27 dropped. Remark lines are left out. Hits run from the ASA's restart on November 9 through December 2. |   |   |   |   |   |   |   |
| Kept: same source and same service, now through gw2 to the new server. Changed: the source, the port, the method or the reach is different. Dropped: nothing carries it over. "Where" points to the section of nftables.conf. |   |   |   |   |   |   |   |
| The ASA had no list for traffic leaving the server network and none for the VPN tunnels, so it let all of that through. On gw2 each of those paths has its own rule. They are on the Connections sheet and in sections 4f to 4l of nftables.conf. |   |   |   |   |   |   |   |
| List | Line | Old rule | Who or what | Hits | Decision | Why | Where in the new file |
| OUTSIDE\_IN | 2 | permit tcp object-group BVHP-SRC host 172.20.10.11 eq ssh | C-101 Brazos Valley Health Plan | 48 | Changed | Same two sources, but to an SFTP address of their own. Their contract (Exhibit C) does not let them share one with other clients. | 4b, C-101 |
| OUTSIDE\_IN | 3 | permit tcp host 203.0.113.24 host 172.20.10.11 eq ssh | C-104 Pecan Grove FCU | 24 | Kept | Current client. Same source and service. The client needs a new login key, see Connections. | 4a, C-104 |
| OUTSIDE\_IN | 4 | permit tcp host 203.0.113.37 host 172.20.10.11 eq ssh | C-107 Town of Sunnybrook | 4 | Changed | Same source, but to an SFTP address of its own. Its old software needs a signed exception, which must not affect other clients. | 4b, C-107 |
| OUTSIDE\_IN | 5 | permit tcp host 198.51.100.164 host 172.20.10.11 eq ssh | F-031 Arroyo Heating Oil | 0 | Dropped | Contract ended 06/30/2022. No hits. | None |
| OUTSIDE\_IN | 6 | permit tcp object-group NPAY-SRC host 172.20.10.11 eq ssh | C-112 Northgate Pay | 153 | Kept | Current client. They send from three machines in this block (.49, .50, .51). | 4a, C-112 |
| OUTSIDE\_IN | 8 | permit tcp any host 172.20.10.11 eq ssh | Anyone on the internet | 805 | Dropped | Temporary rule from March 2021, never removed. It broke the rule that only the portal is open to anyone, and it hid every line below it. The 805 hits: 577 from 46 outside scanners, 201 from current clients whose own lines are further down, 24 from Ellis Auto Finance, 3 from what looks like … | None. Each client has its own rule |
| OUTSIDE\_IN | 9 | permit tcp host 203.0.113.70 host 172.20.10.11 eq ssh | C-115 Lakewood Community CU | 0 | Changed | Current client. A second source, 198.51.100.140, is added. They used it on Nov 18, 27 and 28. Waiting for them to confirm it is theirs. | 4a, C-115 (two rules) |
| OUTSIDE\_IN | 10 | permit tcp host 198.51.100.168 host 172.20.10.11 eq ssh | F-036 Lamar County CU | 0 | Dropped | Merged into Permian Basin Teachers CU in 2023. No traffic from this address. | None |
| OUTSIDE\_IN | 11 | permit tcp host 203.0.113.84 host 172.20.10.11 eq ssh | C-118 Harwood Casualty | 0 | Kept | Current client. No hits because they send quarterly. Next file January 5. | 4a, C-118 |
| OUTSIDE\_IN | 12 | permit tcp host 203.0.113.97 host 172.20.10.11 eq ssh | C-121 Bluebonnet Savings | 0 | Kept | Current client. No hits because they send once a year. Next file January 6. | 4a, C-121 |
| OUTSIDE\_IN | 13 | permit tcp host 203.0.113.103 host 172.20.10.11 eq ssh | C-123 Mustang Receivables | 0 | Kept | Current client. Same source, same service, now to mft02. | 4a, C-123 |
| OUTSIDE\_IN | 14 | permit tcp host 198.51.100.171 host 172.20.10.11 eq ssh | F-038 Ridgelea Pediatrics | 0 | Dropped | Contract ended 12/31/2023. No traffic. | None |
| OUTSIDE\_IN | 15 | permit tcp host 203.0.113.110 host 172.20.10.11 eq ssh | C-126 DFW Orthopedic Partners | 0 | Changed | Current client. Their address becomes 203.0.113.142 on December 21. They move on December 22, so only the new one is needed. | 4a, C-126 |
| OUTSIDE\_IN | 16 | permit tcp host 203.0.113.118 host 172.20.10.11 eq ssh | C-128 Tarrant Valley Dental | 0 | Kept | Current client. Same source, same service, now to mft02. | 4a, C-128 |
| OUTSIDE\_IN | 17 | permit tcp host 203.0.113.126 host 172.20.10.11 eq ssh | C-130 Red Oak MUD | 0 | Kept | Current client. Same source, same service, now to mft02. | 4a, C-130 |
| OUTSIDE\_IN | 18 | permit tcp host 203.0.113.131 host 172.20.10.11 eq ssh | C-131 Rowlett Creek | 0 | Kept | Current client. Same source, same service, now to mft02. | 4a, C-131 |
| OUTSIDE\_IN | 19 | permit tcp host 198.51.100.175 host 172.20.10.11 eq ssh | F-040 Kaufman Rural Water | 0 | Dropped | Contract ended 03/31/2024. No traffic. | None |
| OUTSIDE\_IN | 20 | permit tcp host 198.51.100.179 host 172.20.10.11 eq ssh | F-041 Osage Plains Insurance | 0 | Dropped | Contract ended 08/31/2024. No traffic. | None |
| OUTSIDE\_IN | 21 | permit tcp object-group CRES-SRC host 172.20.10.11 eq ssh | C-134 Crestline Mortgage | 0 | Kept | Current client. They use both addresses in turn, so both stay. | 4a, C-134 |
| OUTSIDE\_IN | 22 | permit tcp host 203.0.113.158 host 172.20.10.11 eq ssh | C-137 Trinity Bend Court | 0 | Kept | Current client. Same source, same service, now to mft02. | 4a, C-137 |
| OUTSIDE\_IN | 23 | permit tcp host 203.0.113.166 host 172.20.10.11 eq ssh | C-139 Silver Creek Gas | 0 | Kept | Current client. Same source, same service, now to mft02. | 4a, C-139 |
| OUTSIDE\_IN | 24 | permit tcp host 198.51.100.183 host 172.20.10.11 eq ssh | F-044 Duck Creek Apartments | 0 | Dropped | Contract ended 01/31/2025. No traffic. | None |
| OUTSIDE\_IN | 25 | permit tcp host 203.0.113.172 host 172.20.10.11 eq ssh | C-142 Permian Basin Teachers CU | 0 | Kept | Current client. Same source, same service, now to mft02. | 4a, C-142 |
| OUTSIDE\_IN | 26 | permit tcp host 203.0.113.189 host 172.20.10.11 eq ssh | F-049 Ellis Auto Finance | 0 | Dropped | Contract ended 10/31/2026. An old job still tries every night at 03:40 and is refused because the login is locked. Ellis says it has asked its own people to turn it off. | None |
| OUTSIDE\_IN | 28 | permit tcp host 203.0.113.61 host 172.20.10.11 eq ftp | C-109 Caprock Electric | 17 | Changed | Plain FTP becomes FTP over TLS. Same source, port 21, plus data ports 61000 to 61049. | 4c, C-109 |
| OUTSIDE\_IN | 29 | permit tcp host 203.0.113.61 host 172.20.10.11 eq ftp-data | C-109 Caprock Electric | 0 | Dropped | FTP data in active mode, never used. Caprock uses passive mode, covered by the 50 data ports. | None. See 4c |
| OUTSIDE\_IN | 30 | permit tcp host 198.51.100.186 host 172.20.10.11 eq ftp | F-046 Grapevine Springs Dental | 0 | Dropped | Contract ended 05/31/2025. Plain FTP. No hits. | None |
| OUTSIDE\_IN | 32 | permit tcp any host 172.20.10.30 eq https | X-07 Proof approval portal | 11464 | Kept | The one service that is open to anyone. | 4d |
| OUTSIDE\_IN | 33 | permit tcp any host 172.20.10.30 eq www | X-07 Proof approval portal | 137 | Kept | portal01 only uses it to send people to HTTPS. | 4d |
| OUTSIDE\_IN | 35 | permit tcp any host 172.20.10.40 eq smtp | Old mail relay | 0 | Dropped | Mail moved to the hosted service in 2023. The relay is gone. No hits. | None |
| OUTSIDE\_IN | 36 | permit tcp any host 172.20.10.40 eq https | Old mail relay | 0 | Dropped | Same machine, gone since 2023. No hits. | None |
| OUTSIDE\_IN | 38 | permit tcp host 203.0.113.180 host 10.60.0.31 eq 5900 | X-06 Ridgeway, inserter 1 | 43 | Dropped | VNC from outside is not allowed (IT-021 3.5). Their support connector calls out to them instead. | 4i, X-06 replaces it |
| OUTSIDE\_IN | 39 | permit tcp host 203.0.113.180 host 10.60.0.32 eq 5900 | X-06 Ridgeway, inserter 2 | 2 | Dropped | Same. The connector covers both inserters. | 4i, X-06 replaces it |
| OUTSIDE\_IN | 40 | permit tcp host 203.0.113.180 host 10.60.0.31 eq telnet | X-06 Ridgeway, inserter 1 | 0 | Dropped | Telnet from outside. Not allowed (IT-021 3.5). No hits. | None |
| OUTSIDE\_IN | 42 | permit tcp host 198.51.100.197 host 10.40.10.30 eq 3389 | Backup vendor | 0 | Dropped | Remote desktop to backup01, opened for one restore in August 2022. No hits. | None |
| OUTSIDE\_IN | 43 | permit icmp any any echo-reply | Ping replies | 0 | Changed | No open rule needed. gw2 lets in replies only when we asked. No hits. | 4, first rule |
| OUTSIDE\_IN | 44 | permit icmp any any unreachable | Network error messages | 3127 | Changed | Let in only when they belong to a conversation that was already allowed. | 4, first rule |
| OUTSIDE\_IN | 45 | permit icmp any any time-exceeded | Network error messages | 48 | Changed | Same as line 44. | 4, first rule |
| OUTSIDE\_IN | 46 | permit icmp any host 172.20.10.11 echo | Ping to mft01 from anyone | 611 | Dropped | Only the portal may be open to anyone (IT-021 5.2). SFTP does not need ping. The log does not show who sends these 611, so a client's up/down monitor may stop working. | None |
| OUTSIDE\_IN | 47 | deny ip any any log informational interval 300 | Everything else | 4190 | Kept | Refuse and log. gw2 does the same on every path, not only this one. | 4m, and section 2 |
| DMZ\_IN | 2 | permit tcp host 172.20.10.11 host 10.40.20.15 eq 445 | mft01 to intake01 | 511 | Dropped | The file share push goes away with mft01. intake01 now collects from mft02 over SFTP, so the DMZ opens nothing into intake01. | 4f, intake01 to mft02 |
| DMZ\_IN | 3 | permit tcp host 172.20.10.11 host 10.40.20.15 eq netbios-ssn | mft01 to intake01 | 0 | Dropped | Older form of the same file share. No hits. | None |
| DMZ\_IN | 4 | permit tcp host 172.20.10.11 any eq ssh | mft01 to anywhere, SSH | 0 | Dropped | mft01 never used it. File pulls and pushes run from intake01. | None |
| DMZ\_IN | 5 | permit tcp host 172.20.10.11 host 10.40.10.40 eq https | mft01 patches | 24 | Changed | Source is now mft02 and portal01. The ASA has been refusing mft02's patch check every night at 03:40. | 4e |
| DMZ\_IN | 7 | permit ip host 172.20.10.30 any | portal01 to anywhere | 43687 | Dropped | Temporary since November 2022. The missing piece was the proof PDFs on compfs, which now have a rule of their own. The other services portal01 uses have named rules too. | 4e, portal01 rules |
| DMZ\_IN | 8 | permit tcp host 172.20.10.30 host 10.40.30.50 eq 1433 | portal01 to trackdb | 0 | Kept | Needed for job status. It shows no hits only because line 7 caught the traffic first. | 4e |
| DMZ\_IN | 9 | permit tcp host 172.20.10.30 host 10.40.10.6 eq ldap | portal01 to dc01, LDAP | 0 | Changed | Port 636 (LDAPS) instead of 389. Plain LDAP has been off since November 30. | 4e |
| DMZ\_IN | 11 | permit udp 172.20.10.0/24 object-group CCS-NTP-DNS eq domain | DMZ name lookups | 9410 | Changed | Only mft02 and portal01, and only to dc01. Nobody ever asked ntp01 for names. | 4e |
| DMZ\_IN | 12 | permit udp 172.20.10.0/24 object-group CCS-NTP-DNS eq ntp | DMZ time | 2772 | Changed | Only mft02 and portal01, and only to ntp01. Nobody ever asked dc01 for time. | 4e |
| DMZ\_IN | 13 | permit udp 172.20.10.0/24 host 10.40.10.8 eq syslog | DMZ logs, unencrypted | 33600 | Dropped | mft02 and portal01 log over TLS. mft01 was the last one using this. | None |
| DMZ\_IN | 14 | permit tcp 172.20.10.0/24 host 10.40.10.8 eq 6514 | DMZ logs over TLS | 9 | Changed | Only mft02 and portal01 instead of the whole DMZ. | 4e |
| DMZ\_IN | 16 | permit tcp host 172.20.10.40 host 10.40.10.25 eq smtp | Old mail relay | 0 | Dropped | Relay off since 2023, old Exchange server retired. No hits. | None |
| DMZ\_IN | 17 | permit tcp host 172.20.10.40 any eq smtp | Old mail relay | 0 | Dropped | Relay off since 2023. No hits. | None |
| DMZ\_IN | 18 | deny ip any any log informational interval 300 | Everything else | 9 | Kept | Refuse and log. | 4m |
| FLOOR\_IN | 2 | permit tcp 10.60.0.0/24 host 10.40.30.25 eq 445 | Floor to compfs | 3005 | Changed | Only the four presses and two inserters that use it, instead of the whole floor. | 4h |

… (8 more rows in the original file)

**Sheet: Connections**

| Connections: who moves, when, and what they have to change |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Isabella, before you send anything on Monday:<br>1. The outside addresses on this sheet are masked. They are not real. Ask Walter to run his swap on it, and work from the copy he gives you.<br>2. Walter fills in the six yellow cells (commands at the top of sftp@.service). They appear in column G by … |   |   |   |   |   |   |   |   |   |   |   |
| ED25519 | New key, SHA256 form: | \[Walter to fill in\] |   |   | \[Walter to fill in\] | &lt;- MD5 form, shown by older software |   |   |   |   |   |
| ECDSA | New key, SHA256 form: | \[Walter to fill in\] |   |   | \[Walter to fill in\] | &lt;- MD5 form, shown by older software |   |   |   |   |   |
| RSA | New key, SHA256 form: | \[Walter to fill in\] |   |   | \[Walter to fill in\] | &lt;- MD5 form, shown by older software |   |   |   |   |   |
| ID | Who | Who connects to whom | Address and port with us, or where we come from | Source addresses we allow | What they change on their side | New server key to quote | Move night | First use after the move | Notice, business days | Last notice day | For us only: checks and reasons |
| Clients that send us files |   |   |   |   |   |   |   |   |   |   |   |
| C-101 | Brazos Valley Health Plan<br>Login bvhp | They connect to us | 192.0.2.69 port 22 (SFTP)<br>Reserved for you alone | 203.0.113.10<br>203.0.113.11 | 1. Allow outbound connections to 192.0.2.69, port 22. This address serves only the Plan (Exhibit C).<br>2. On Tuesday, January 5, after 8:00 PM Central, change the address you send to from 198.51.100.21 to 192.0.2.69.<br>3. Our server has a new key. Accept it only if its fingerprint matches the one … | ECDSA  \[Walter to fill in\]<br>RSA  \[Walter to fill in\] | 2027-01-05 | Wed Jan 6, 02:00 | 10 | 2026-12-21 | Isabella: this is the formal written notice under C-5. It must carry the fingerprint. December 17 is the last day it can go out and still count for January 5.<br>Walter: compare what 172.20.10.22 offers with Exhibit C-2 before January 5 (how is in sftp-bvhp.conf). They scan it that week. |
| C-104 | Pecan Grove Federal Credit Union<br>Login pgfcu | They connect to us | 192.0.2.68 port 22 (SFTP) | 203.0.113.24 | 1. Make a new login key on your key screen. Choose ECDSA, 256. Send us the public half by Monday, December 14. Your present RSA key will not work on the new server.<br>2. Allow outbound connections to 192.0.2.68, port 22.<br>3. On Tuesday, December 15, between 8:00 PM and your 10:30 PM file, change … | ECDSA  \[Walter to fill in\]<br>or, in older software, \[Walter to fill in\] | 2026-12-15 | Tue Dec 15, 22:30 | 5 | 2026-12-14 | Walter: when the new public key arrives, confirm its fingerprint with John Sanchez by phone, then put it in /etc/ssh/client\_keys/pgfcu on mft02. Leave the old key on mft01.<br>Why: their software (JSch 0.1.54) can only sign with an RSA key using SHA-1. With ECDSA it meets our standard, so no … |
| C-107 | Town of Sunnybrook Water Utilities<br>Login sunnybrook | They connect to us | 192.0.2.71 port 22 (SFTP)<br>Reserved for you alone | 203.0.113.37 | 1. Encrypt every file with the Cedar Crest PGP key attached to this notice, before it leaves your server. Please start with your Monday, December 14 file if you can. We need to have received one encrypted file before you move.<br>2. Ask the county to allow your server out to 192.0.2.71, port 22. No … | RSA  \[Walter to fill in\]<br>(newer software shows \[Walter to fill in\]) | 2026-12-15 | Mon Dec 21, 06:00 | 5 | 2026-12-14 | Walter: give Isabella our public PGP key today. It must be an RSA key. GnuPG on Red Hat 6 cannot use the newer kinds. Set intake01 to decrypt this client's files, and give Aaron Luna the PGP fingerprint by phone.<br>Do not start sftp@sunnybrook until Olivia has signed the exception and an encrypted … |
| C-109 | Caprock Electric Cooperative<br>Login caprock | They connect to us | 192.0.2.68 port 21 (FTPS, explicit TLS)<br>Data ports 61000 to 61049 | 203.0.113.61 | 1. Ask your firewall group to open outbound ports 21 and 61000 through 61049 (50 ports) to 192.0.2.68.<br>2. On Tuesday, December 15, after 8:00 PM Central, switch to your new FTPS client: address 192.0.2.68, port 21, explicit TLS, passive mode, TLS 1.2 or later. The files must be encrypted as well … | Not used. FTPS uses the certificate | 2026-12-15 | Wed Dec 16, 18:15 | 5 | 2026-12-14 | Walter: set a new password on mft02 and read it to them by phone. The old one has been crossing the internet unencrypted.<br>Isabella: ask for a short test after the change. Their new program has not talked to us yet. |
| C-112 | Northgate Pay, LLC<br>Login npay | They connect to us | 192.0.2.68 port 22 (SFTP) | 203.0.113.48/29<br>(.48 to .55) | 1. Allow outbound connections from your side to 192.0.2.68, port 22.<br>2. On Thursday, December 10, after 8:00 PM Central and before your next file, change the address you send to from 198.51.100.21 to 192.0.2.68.<br>3. Our server has a new key. Accept it only if its fingerprint matches the one in … | ED25519  \[Walter to fill in\] | 2026-12-10 | Fri Dec 11, first hourly file | 3 | 2026-12-10 | First client through the new gateway. Walter: watch the C-112 counter on Friday morning. |
| C-115 | Lakewood Community Credit Union<br>Login lwccu | They connect to us | 192.0.2.68 port 22 (SFTP) | 203.0.113.70<br>198.51.100.140 (if they confirm it) | 1. Allow outbound connections from your side to 192.0.2.68, port 22.<br>2. On Tuesday, December 15, between 8:00 PM and your 11:15 PM file, change the address you send to from 198.51.100.21 to 192.0.2.68.<br>3. Our server has a new key. Accept it only if its fingerprint matches the one in this … | ECDSA  \[Walter to fill in\] | 2026-12-15 | Tue Dec 15, 23:15 | 5 | 2026-12-14 | Isabella: call them as well, do not rely on the letter. Their reply of November 9 said only .70.<br>Walter: if they say it is not theirs, or have not answered by December 15, delete that one rule in section 4a and load the file again. If it is not theirs, tell Olivia the same day: someone else … |
| C-118 | Harwood Casualty Insurance<br>Login harwood | They connect to us | 192.0.2.68 port 22 (SFTP) | 203.0.113.84 | 1. Allow outbound connections from your side to 192.0.2.68, port 22.<br>2. On Tuesday, December 22, after 8:00 PM Central and before your next file, change the address you send to from 198.51.100.21 to 192.0.2.68.<br>3. Our server has a new key. Accept it only if its fingerprint matches the one in … | Any one of:<br>ED25519  \[Walter to fill in\]<br>ECDSA  \[Walter to fill in\]<br>RSA  \[Walter to fill in\] | 2026-12-22 | Test Dec 23 to 30, then Tue Jan 5 | 10 | 2026-12-21 | Isabella: chase the test by December 28.<br>Walter: if the test fails, they send the January 5 file to mft01, which is still up, and we fix it afterward. MOVEit Automation should handle all of this, but the folder does not prove it. |
| C-121 | Bluebonnet Savings Bank<br>Login bluebonnet | They connect to us | 192.0.2.68 port 22 (SFTP) | 203.0.113.97 | 1. Allow outbound connections from your side to 192.0.2.68, port 22.<br>2. On Tuesday, December 22, after 8:00 PM Central and before your next file, change the address you send to from 198.51.100.21 to 192.0.2.68.<br>3. Our server has a new key. Accept it only if its fingerprint matches the one in … | Any one of:<br>ED25519  \[Walter to fill in\]<br>ECDSA  \[Walter to fill in\]<br>RSA  \[Walter to fill in\] | 2026-12-22 | Test Dec 23 to 30, then Wed Jan 6 | 10 | 2026-12-21 | Same plan as Harwood. Their login key on file may be from the old server, so the test also tells us whether it still works.<br>The 1099s must be in the mail by February 1. |
| C-123 | Mustang Receivables Management<br>Login mustang | They connect to us | 192.0.2.68 port 22 (SFTP) | 203.0.113.103 | 1. Allow outbound connections from your side to 192.0.2.68, port 22.<br>2. On Thursday, December 17, after 8:00 PM Central and before your next file, change the address you send to from 198.51.100.21 to 192.0.2.68.<br>3. Our server has a new key. Accept it only if its fingerprint matches the one in … | ED25519  \[Walter to fill in\] | 2026-12-17 | Fri Dec 18, 17:30 | 5 | 2026-12-14 |   |
| C-126 | DFW Orthopedic Partners<br>Login dfwortho | They connect to us | 192.0.2.68 port 22 (SFTP) | 203.0.113.142 | 1. Allow outbound connections from your side to 192.0.2.68, port 22.<br>2. On Tuesday, December 22, after 8:00 PM Central and before your next file, change the address you send to from 198.51.100.21 to 192.0.2.68.<br>3. Our server has a new key. Accept it only if its fingerprint matches the one in … | ED25519  \[Walter to fill in\] | 2026-12-22 | Wed Dec 23, 19:00 | 5 | 2026-12-14 | Moved after their provider change on purpose, so we only need one address. Isabella: if their change slips past December 22, they do not move that night. Tell Walter. |
| C-128 | Tarrant Valley Dental Plan<br>Login tvdp | They connect to us | 192.0.2.68 port 22 (SFTP) | 203.0.113.118 | 1. Allow outbound connections from your side to 192.0.2.68, port 22.<br>2. On Tuesday, January 5, after 8:00 PM Central and before your next file, change the address you send to from 198.51.100.21 to 192.0.2.68.<br>3. Our server has a new key. Accept it only if its fingerprint matches the one in … | ECDSA  \[Walter to fill in\] | 2027-01-05 | Wed Jan 6, 01:30 | 15 | 2026-12-30 | Their 15 days end on December 30. December 31 is a no-change day, so January 5 is the first night. |
| C-130 | Red Oak Municipal Utility District<br>Login romud | They connect to us | 192.0.2.68 port 22 (SFTP) | 203.0.113.126 | 1. Allow outbound connections from your side to 192.0.2.68, port 22.<br>2. On Thursday, December 10, after 8:00 PM Central and before your next file, change the address you send to from 198.51.100.21 to 192.0.2.68.<br>3. Our server has a new key. Accept it only if its fingerprint matches the one in … | ECDSA  \[Walter to fill in\]<br>or, in older software, \[Walter to fill in\] | 2026-12-10 | Wed Dec 16, 05:30 | 3 | 2026-12-10 | No exception needed. Their server is old, but the log shows it can use settings that meet our standard, and their 2023 key is ECDSA. |
| C-131 | Rowlett Creek Community Management<br>Login rowlettcm | They connect to us | 192.0.2.68 port 22 (SFTP) | 203.0.113.131 | 1. Allow outbound connections from your side to 192.0.2.68, port 22.<br>2. On Thursday, December 17, after 8:00 PM Central and before your next file, change the address you send to from 198.51.100.21 to 192.0.2.68.<br>3. Our server has a new key. Accept it only if its fingerprint matches the one in … | ECDSA  \[Walter to fill in\] | 2026-12-17 | Test by Dec 30, then Fri Jan 1 | 5 | 2026-12-14 | Isabella: chase the test by December 28. |
| C-134 | Crestline Mortgage Servicing<br>Login crestline | They connect to us | 192.0.2.68 port 22 (SFTP) | 203.0.113.150<br>203.0.113.151 | 1. Allow outbound connections from your side to 192.0.2.68, port 22.<br>2. On Tuesday, January 5, after 8:00 PM Central and before your next file, change the address you send to from 198.51.100.21 to 192.0.2.68.<br>3. Our server has a new key. Accept it only if its fingerprint matches the one in … | RSA  \[Walter to fill in\]<br>or, in older software, \[Walter to fill in\] | 2027-01-05 | Wed Jan 6, 00:30 | 15 | 2026-12-30 | Their 15 days end on December 30, so January 5 is the first night.<br>Their connection settings match ours. The log does not show how they sign in, so we have to ask. If the login fails on January 5, they go back to mft01 that night and try again on January 7. |
| C-137 | Trinity Bend Municipal Court<br>Login tbcourt | They connect to us | 192.0.2.68 port 22 (SFTP) | 203.0.113.158 | 1. Allow outbound connections from your side to 192.0.2.68, port 22.<br>2. On Thursday, December 17, after 8:00 PM Central and before your next file, change the address you send to from 198.51.100.21 to 192.0.2.68.<br>3. Our server has a new key. Accept it only if its fingerprint matches the one in … | ED25519  \[Walter to fill in\] | 2026-12-17 | Fri Dec 18, 16:00 | 5 | 2026-12-14 |   |
| C-139 | Silver Creek Gas Utilities<br>Login silvercreek | They connect to us | 192.0.2.68 port 22 (SFTP) | 203.0.113.166 | 1. Allow outbound connections from your side to 192.0.2.68, port 22.<br>2. On Tuesday, December 22, after 8:00 PM Central and before your next file, change the address you send to from 198.51.100.21 to 192.0.2.68.<br>3. Our server has a new key. Accept it only if its fingerprint matches the one in … | ECDSA  \[Walter to fill in\] | 2026-12-22 | Tue Dec 29, 04:00 | 10 | 2026-12-21 |   |
| C-142 | Permian Basin Teachers Credit Union<br>Login permtcu | They connect to us | 192.0.2.68 port 22 (SFTP) | 203.0.113.172 | 1. Allow outbound connections from your side to 192.0.2.68, port 22.<br>2. On Thursday, January 7, between 8:00 PM and your 9:45 PM file, change the address you send to from 198.51.100.21 to 192.0.2.68.<br>3. Our server has a new key. Accept it only if its fingerprint matches the one in this … | ED25519  \[Walter to fill in\] | 2027-01-07 | Thu Jan 7, 21:45 | 20 | 2027-01-07 | Their 20 days end on January 7. They move that night. |
| Bank, plant, vendors, destinations and the floor |   |   |   |   |   |   |   |   |   |   |   |
| X-01 | Trinity Commerce Bank | Both ways, through the VPN | VPN peer 192.0.2.66<br>They reach us at 192.168.244.10 port 1364 (Connect:Direct), plus ping<br>We connect from 192.168.244.10 to 10.188.4.20 port 22 (SFTP) | VPN: 203.0.113.225<br>Inside the VPN: 10.188.4.21 | Request 26-3381:<br>1. Our new peer address is 192.0.2.66, in place of 198.51.100.18. Our IKE identity is the same address.<br>2. Our device is Debian 12 with strongSwan 5.9.8.<br>3. We accept sections 2, 3 and 4 of your form as written: IKEv2, AES-256-GCM, SHA-384, group 20, one child SA for each … | Not used. Shared key by phone | 2027-01-12 | Wed Jan 13, about 01:00 | 10 | 2026-12-21 | Isabella: fill in lines 1 and 2 of section 1 on the bank's form and send it back with the notice.<br>Walter: swap the key into swanctl.conf that evening. Move the 10.188.4.0/24 route. Check both child tunnels are up and that the bank sees ping replies before their engineer hangs up. |
| X-02 | Irving plant (ours) | Both ways, through the VPN | VPN peer 192.0.2.66 | VPN: 198.51.100.210<br>Inside the VPN: 10.70.0.15 | Walter sets the FortiGate to the values listed in swanctl.conf, with peer 192.0.2.66 and a new shared key. | Not used. Shared key | 2026-12-08 | Wed Dec 9, about 05:00 | 0 | None required | No notice to send. Walter: test a print from comp01 to both Irving presses, and a job fetch and name lookup from irv-job01. |
| X-03 | Cross Timbers Gas | We connect to them, from intake01 | We come from 192.0.2.66<br>We connect to 203.0.113.120 port 10022 (SFTP) | None. Nothing comes in | On Tuesday, December 22, between 8:00 and 11:00 PM Central, replace 198.51.100.18 with 192.0.2.66 on your allow list. It is one address, not a range.<br>Our login and key stay the same. | Not used. We check theirs | 2026-12-22 | Wed Dec 23, 05:10 | 10 | 2026-12-21 | Walter: change the route on intake01 that night and run one pull by hand. |
| X-04 | Concho Title | We connect to them, from intake01 | We come from 192.0.2.66<br>We connect to 192.0.2.150 port 22 (SFTP) | None. Nothing comes in | Please add 192.0.2.66 to your allow list by Tuesday, December 15. Remove 198.51.100.18 on or after December 17.<br>Our login and key stay the same. | Not used. We check theirs | 2026-12-15 | Wed Dec 16, 20:05 | 5 | 2026-12-14 | Walter: our delivery runs at 8:05 PM. Let that one finish, then change the route. |
| X-05 | USPS PostalOne! | We connect to them, from postal01 | We come from 192.0.2.66<br>We connect to 192.0.2.200 port 443 (HTTPS) | None. Nothing comes in | Nothing. They keep no allow list. | Not used | 2026-12-08 | Wed Dec 9, morning | 0 | None required | No notice to send. Walter: postal01 needs its route changed too. It works until about 10 PM, so do it after that. |
| X-06 | Ridgeway Inserting Systems | Our connector calls them | We come from 192.0.2.66 (10.60.0.5 inside)<br>We connect to 203.0.113.181 port 443 (TLS) | None. 203.0.113.180 is no longer allowed in | From Thursday, December 17, use the support connector for both inserters and stop using VNC. Direct connections from 203.0.113.180 will be refused. The connector will reach you from 192.0.2.66. | Not used | 2026-12-17 | Next support session | 0 | None required | Isabella: send them this on Monday too.<br>Moves with the floor. Walter: ask Ridgeway to open a session to each inserter through the connector before December 17, while VNC still works. |
| X-07 | Proof approval portal | Anyone with a login connects to us | 192.0.2.70 ports 443 and 80<br>portal.cedarcreststatement.com | Anyone | Nothing. The name stays the same. | Not used | 2026-12-10 | Same night | 0 | None required | No notice to send. Walter: shorten the DNS lifetime (TTL) to 5 minutes by December 8. On the night, change the DNS record, portal01's default route and the core switch route for 172.20.10.30 together. |
| Internal | Production floor (10.60.0.0/24)<br>4 presses, 2 inserters, Ridgeway connector | Both ways with the server network | Gateway becomes 10.60.0.2 | Named machines only, see 4g, 4h and 4i of nftables.conf | Walter and Production change the gateway on all seven machines from 10.60.0.1 to 10.60.0.2, and the core switch route for the floor. | Not used | 2026-12-17 | Same night | 0 | None required | Not in the original plan. The floor reaches compfs and trackdb through the ASA today, so it has to move before the ASA goes off. Agree the hour with Production: presses have been busy until midnight. |
| Seen in the logs, not moving |   |   |   |   |   |   |   |   |   |   |   |
| F-049 | Ellis Auto Finance | They connect to us | None | None. 203.0.113.189 is refused | No move notice. Ask them again to turn off the old job. It still runs every night at 03:40. | Not used | Not moving | None |   |   | Contract ended October 31. The login is locked and nothing has got in. |
| Not in register | 203.0.113.203 port 443, contacted by comp-ws7 (10.40.30.77) | Goes out from us | None | Refused | No notice. Do not contact anyone about it. | Not used | Not moving | None |   |   | Nobody has accounted for this traffic and gw2 refuses it. Olivia Ortiz has the details. Please do not discuss it. Walter: do not shut down, restart or clean this machine. |
| Not in register | 203.0.113.215 port 443, contacted by press 2 (10.60.0.22) | Goes out from us | None | Refused until Production identifies it | No notice. | Not used | Not moving | None |   |   | About 18 KB out every Monday at 06:00. It looks like a routine report to the press maker, but that is a guess. Walter: ask Production before December 17. The rule is ready in section 4i if it is wanted. |

## memo.docx

[Open the file](output/memo.docx) · Word document, 40 KB

**To:** Olivia Ortiz, Director of IT  
**From:** Information Security (handover from Jamal Ross)  
**Date:** Monday, December 7, 2026  
**Subject:** New gateway: one thing to deal with today, two to sign or order

The new gateway can start taking traffic tomorrow night, and everyone can be moved by Tuesday, January 12. That is twelve days after the old circuit is due to be cut off, so it needs one more month. First, though, the old firewall's log shows something that cannot wait.

#### What we need from you

| **By when**                                 | **What**                                                                                                                                                                                                                                 | **Cost** |
|---------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------|
| **Today**                                   | **Decide how to handle a workstation that is sending large amounts of data out every night.** We recommend isolating it now. Details are below.                                                                                          | None     |
| **Today, before Isabella's notices go out** | **Decide whether to tell Brazos Valley Health Plan that the old server does not meet Exhibit C.** We recommend telling them, with the January 5 fix date. See the table below.                                                           | None     |
| **Friday, December 11, 5:00 PM**            | **Order January on the Elm Fork circuit.** Email orders@elmforkcomm.com: "Disconnect order 88-41207. Please continue circuit EFC-DAL-20417 for one month, January 2027, at \$2,350." After the deadline they cannot undo the disconnect. | \$2,350  |
| **Tuesday, December 15**                    | **Sign the Sunnybrook exception** at the end of this memo. Without it they stay on the old server.                                                                                                                                       | None     |
| **This week**                               | **Name a new owner for log01 and the gateway rules, and have Walter close Jamal's accounts,** including his administrator login on the ASA.                                                                                              | None     |

#### The workstation: comp-ws7

Composition workstation 7 (10.40.30.77) sent **35.8 GB** to an internet address, 203.0.113.203, between November 14 and December 2. It happens every night between 2:10 and 3:00 AM, weekends and Thanksgiving included, and the machine belongs to the day shift. The address is not in any of our records. The log ends on December 2, so assume it is still going on. We do not know what was sent. It may turn out to be an unapproved backup, but this machine is on the network that handles client statements, so please treat it as a possible data loss until we know.

We recommend that Walter unplug its network cable today, leave it switched on, and not restart or clean it. He should copy the ASA and log01 logs somewhere safe. Charles Palmer should open an incident and, once the machine is isolated, ask Composition what it is. **If we confirm that Brazos Valley data went out, their contract gives us 24 hours to tell their Privacy Office.** Other client contracts may have similar terms; they were not in the folder. The new gateway refuses this traffic, but the old one allows it until it is switched off, so do not wait for the move.

#### Connections that cannot move as they are

| **Who**                                                     | **What is in the way**                                                                                                                                                                                                                 | **What we are doing**                                                                                     | **Moves**           |
|-------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------|---------------------|
| Trinity Commerce Bank                                       | Change freeze December 14 to January 8, no exceptions. The old tunnel also uses encryption our standard no longer allows.                                                                                                              | New tunnel built to the bank's form. Their engineer is needed on the line that night.                     | Jan 12              |
| Brazos Valley Health Plan                                   | No changes December 18 to January 3. Exhibit C, which you signed in June, forbids any address they use from offering encryption that Northgate Pay needs. **The old server breaks that rule today,** and they may scan it at any time. | They get an address of their own that meets Exhibit C and admits nobody else.                             | Jan 5               |
| Crestline, Tarrant Valley Dental, Permian Basin Teachers CU | They need 15, 15 and 20 business days' notice, which runs past December 31.                                                                                                                                                            | They move on the first night their notice allows. We need Crestline to confirm how its software signs in. | Jan 5, Jan 5, Jan 7 |
| Town of Sunnybrook                                          | Server too old for our standard until April. Its file also holds bank account numbers, so it is Restricted, not Confidential as the register says.                                                                                     | An address of their own, a signed exception, and every file PGP-encrypted before it is sent.              | Dec 15              |
| Pecan Grove FCU                                             | Its login key only works with an outdated signature. The software is frozen until April.                                                                                                                                               | They make a new type of key themselves. No exception needed.                                              | Dec 15              |
| Caprock Electric                                            | Sends by plain FTP.                                                                                                                                                                                                                    | Moves to encrypted FTP, with a new password.                                                              | Dec 15              |
| Ridgeway (inserter support)                                 | Connects in by VNC, which is not allowed.                                                                                                                                                                                              | Uses the connector they installed in November, which only calls out.                                      | Dec 17              |
| Harwood, Bluebonnet                                         | Both have new software that has never connected to us. Their next files are due January 5 and 6.                                                                                                                                       | Test files December 23 to 30. If a test fails, they use the old server for January.                       | Dec 22              |

**Why January, and only January.** Without it, the first three rows, five connections in all, stop working at the end of December 31. One month leaves five more change nights after the bank's date if something slips. February would be another \$2,350 and can only be ordered in the same email. We do not think it is worth it.

#### Who moves when

| **Night**               | **Who moves**                                                                                                      |
|-------------------------|--------------------------------------------------------------------------------------------------------------------|
| Tue Dec 8               | Gateway goes live. Irving plant, USPS                                                                              |
| Thu Dec 10              | Northgate Pay, Red Oak, proof approval portal                                                                      |
| Tue Dec 15              | Pecan Grove, Sunnybrook, Caprock, Lakewood, Concho Title                                                           |
| Thu Dec 17              | Mustang, Rowlett Creek, Trinity Bend, production floor with Ridgeway                                               |
| Tue Dec 22              | Harwood, Bluebonnet, DFW Orthopedic, Silver Creek, Cross Timbers. December 29 is kept free for anything that slips |
| Tue Jan 5 and Thu Jan 7 | Brazos Valley, Crestline and Tarrant Valley on the 5th. Permian Basin on the 7th                                   |
| Tue Jan 12              | Trinity Commerce Bank. After that the ASA and mft01 can be switched off                                            |

#### Also worth knowing

- **The old server has been open to the whole internet since March 2021** because a temporary rule was never removed. Since November 9, 46 unknown addresses tried it 577 times. None logged in during the ten days of server logs we have. The rule has to stay until the last client moves, then it goes with the ASA.

- **The new gateway has been on the internet since December 1 with no rules loaded.** Walter should unplug its outside cable until tomorrow night.

- **Lakewood sent files from an address it has not told us about,** three times in November. The server log covers two of those nights and shows their own key, so it is probably their backup line. Isabella is calling them. If it is not theirs, someone else has their key.

- **Press 2 contacts an unlisted address every Monday.** The amounts are tiny and it is probably a report to the maker. It stays blocked on the new gateway unless Production claims it.

- **The production floor has to move as well,** on December 17. It was not in the plan. Its machines reach their job files through the ASA, so printing would stop when the ASA goes off. Production needs to agree the hour.

- **Do not let the ASA or mft01 be wiped after January 12.** They hold evidence for the comp-ws7 question.

- **Addresses in this memo are masked,** like everything on the project share. Walter can give you the real ones.

[TABLE]

## nftables.conf

[Open the file](output/nftables.conf) · CONF file, 27 KB

```
#!/usr/sbin/nft -f
#
# ccs-gw2: firewall and address translation (NAT).   Goes in /etc/nftables.conf
#
# This is the finished state: every client, the bank, Irving, the floor and the
# portal are on gw2 and the ASA is off. It is safe to load on Tuesday, December 8.
# A rule for someone who has not moved yet simply counts zero until they do.
#
# ---------------------------------------------------------------------------
# BEFORE THE FIRST LOAD (Walter)
# ---------------------------------------------------------------------------
#  a. gw2 has been on the internet since December 1 with forwarding on and
#     nothing filtered. Take wan0 down now ("ip link set wan0 down") and bring
#     it up after step 3 below.
#  b. Outside addresses here are the masked ones. Run your swap on this file,
#     then check that nothing was missed. This should print nothing at all:
#       grep -nE '192\.0\.2\.|198\.51\.100\.|203\.0\.113\.' /etc/nftables.conf
#  c. Routes back to mft02. mft02 already answers through gw2, so anything on
#     the server network that talks to it must reach it through gw2 as well, or
#     gw2 sees half a conversation and drops it. On the core switch, and on any
#     server that has its own route:
#       172.20.10.21, .22 and .23  ->  10.40.0.2     Tuesday, before you load
#       172.20.10.30 (portal01)    ->  10.40.0.2     the night the portal moves
#       172.20.10.11 (mft01)       stays on the ASA until mft01 is retired
#     If you skip the first one, your admin session to mft02 port 8022 stops.
#  d. Floor machines use the ASA (10.60.0.1) as their gateway today. On the
#     floor night, change all seven to 10.60.0.2 and point the core switch
#     route for 10.60.0.0/24 at 10.40.0.2. Do both the same night. When the ASA
#     is off, a machine still set to 10.60.0.1 cannot reach compfs or trackdb.
#
# ---------------------------------------------------------------------------
# LOADING IT over SSH from jump01
# ---------------------------------------------------------------------------
#  1. nft -c -f /etc/nftables.conf        (only checks the file)
#  2. Safety net. If you lock yourself out, gw2 unplugs itself from the internet
#     and drops the rules after five minutes:
#       systemd-run --unit=gw2-undo --on-active=5min \
#         sh -c 'ip link set wan0 down; nft flush ruleset'
#  3. nft -f /etc/nftables.conf
#  4. Leave that session open. Open a SECOND session from jump01. If it works:
#       systemctl stop gw2-undo.timer
#       ip link set wan0 up
#       systemctl enable nftables           (loads this file at every boot)
#     Only SSH to 10.40.0.2 from jump01 is accepted. Not 10.60.0.2, not wan0.
#
# ---------------------------------------------------------------------------
# READING IT
# ---------------------------------------------------------------------------
#  * Anything not listed is refused and logged. Kernel log lines start with
#    "gw2-refused". Check that rsyslog on gw2 forwards kernel messages to log01.
#  * IDs such as C-104 and X-03 are the ones in the client exchange register.
#  * "nft list ruleset" shows a counter on each rule. A counter that moves
#    after a client's night is your proof that they have arrived.
#  * A client changes address: change it in its one line, then load again.
#
flush ruleset

# ---------------------------------------------------------------------------
# NAMES
# ---------------------------------------------------------------------------

# Our outside addresses, all on wan0
define OUT_GW        = 192.0.2.66      # gw2 itself, VPN peer, and where we "come from"
define OUT_TRANSFER  = 192.0.2.68      # transfer: SFTP and FTPS, every client but two
define OUT_BVHP      = 192.0.2.69      # SFTP for Brazos Valley Health Plan only
define OUT_PORTAL    = 192.0.2.70      # proof approval portal
define OUT_SUNNYBROOK = 192.0.2.71     # SFTP for Town of Sunnybrook only (exception)

# Exchange DMZ
define MFT02         = 172.20.10.21    # mft02: standard SFTP, FTPS, admin SSH on 8022
define MFT02_BVHP    = 172.20.10.22    # mft02: health plan SFTP service
define MFT02_SUNNY   = 172.20.10.23    # mft02: Sunnybrook SFTP service
define PORTAL01      = 172.20.10.30

# Server network
define GW2_LAN       = 10.40.0.2
define JUMP01        = 10.40.5.10
define NTP01         = 10.40.10.5
define DC01          = 10.40.10.6
define LOG01         = 10.40.10.8
define MON01         = 10.40.10.9
define BACKUP01      = 10.40.10.30
define MIRROR01      = 10.40.10.40
define INTAKE01      = 10.40.20.15
define POSTAL01      = 10.40.20.40
define COMP01        = 10.40.30.20
define COMPFS        = 10.40.30.25
define TRACKDB       = 10.40.30.50

# Production floor
define RGW_CONN      = 10.60.0.5       # Ridgeway support connector
define PRESSES_5001  = { 10.60.0.21, 10.60.0.22 }   # continuous-form presses 1 and 2
define PRESSES_9100  = { 10.60.0.23, 10.60.0.24 }   # cut-sheet printers 3 and 4
define INSERTERS     = { 10.60.0.31, 10.60.0.32 }
define FLOOR_PRINT   = { 10.60.0.21, 10.60.0.22, 10.60.0.23, 10.60.0.24, 10.60.0.31, 10.60.0.32 }
define FLOOR_ALL     = { 10.60.0.5, 10.60.0.21, 10.60.0.22, 10.60.0.23, 10.60.0.24, 10.60.0.31, 10.60.0.32 }

# Irving plant, reached through the tunnel
define IRV_PEER      = 198.51.100.210  # the FortiGate
define IRV_JOB01     = 10.70.0.15
define IRV_PRESSES   = { 10.70.0.40, 10.70.0.41 }

# Trinity Commerce Bank, reached through the tunnel
define TCB_PEER      = 203.0.113.225   # the bank's gateway
define TCB_SFTP      = 10.188.4.20
define TCB_CD        = 10.188.4.21     # Connect:Direct node and tunnel monitor
define US_AT_TCB     = 192.168.244.10  # how the bank sees intake01. They assigned it. Keep it

# Private addresses. These must never cross wan0 outside a tunnel
define PRIVATE       = { 10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16 }

# FTPS data ports for Caprock. Must match PassivePorts in proftpd.conf. Exactly 50
define FTPS_DATA     = 61000-61049


table inet gw2 {

    # =======================================================================
    # 1. CHECKS ON EVERYTHING THAT ARRIVES FROM THE INTERNET
    #    Packets that came out of a tunnel also show up on wan0.
    #    "meta ipsec missing" means the packet did NOT come out of a tunnel.
    # =======================================================================
    chain wan_sanity {
        type filter hook prerouting priority raw; policy accept;

        iifname "wan0" meta ipsec missing ip saddr $PRIVATE \
            limit rate 100/second burst 500 packets \
            log prefix "gw2-refused-spoof " level info comment "Log: private sender straight from the internet"
        iifname "wan0" meta ipsec missing ip saddr $PRIVATE \
            counter drop comment "Nobody can pose as Irving, the bank or our own networks"

        iifname "wan0" meta ipsec missing ip daddr != { $OUT_GW, $OUT_TRANSFER, $OUT_BVHP, $OUT_PORTAL, $OUT_SUNNYBROOK } \
            limit rate 100/second burst 500 packets \
            log prefix "gw2-refused-addr " level info comment "Log: sent to an address we do not use"
        iifname "wan0" meta ipsec missing ip daddr != { $OUT_GW, $OUT_TRANSFER, $OUT_BVHP, $OUT_PORTAL, $OUT_SUNNYBROOK } \
            counter drop comment "The internet can only talk to the outside addresses named above"
    }

    # Tunnel packets carry extra wrapping. This keeps large files from stalling.
    chain tunnel_packet_size {
        type filter hook forward priority mangle; policy accept;
        oifname "wan0" ip daddr { 10.70.0.0/24, 10.188.4.0/24 } tcp flags & (syn | rst) == syn \
            tcp option maxseg size set 1360 comment "Smaller packets into the Irving and bank tunnels"
        iifname "wan0" ip saddr { 10.70.0.0/24, 10.188.4.0/24 } tcp flags & (syn | rst) == syn \
            tcp option maxseg size set 1360 comment "Same, for connections they start"
    }

    # =======================================================================
    # 2. TRAFFIC TO gw2 ITSELF
    # =======================================================================
    chain input {
        type filter hook input priority filter; policy drop;

        iifname "lo" accept comment "gw2 talking to itself"
        ct state established,related accept comment "Answers to conversations already allowed"

        iifname "lan0" ip saddr $JUMP01 ip daddr $GW2_LAN tcp dport 22 \
            counter accept comment "Walter: SSH admin of gw2 from jump01, and nowhere else"
        iifname "lan0" ip saddr $MON01 ip daddr $GW2_LAN udp dport 161 \
            counter accept comment "mon01 polls gw2 over SNMPv3"

        iifname "wan0" ip saddr { $TCB_PEER, $IRV_PEER } ip daddr $OUT_GW udp dport { 500, 4500 } \
            counter accept comment "X-01 bank and X-02 Irving: tunnel setup (IKE)"
        iifname "wan0" ip saddr { $TCB_PEER, $IRV_PEER } ip daddr $OUT_GW ip protocol esp \
            counter accept comment "X-01 bank and X-02 Irving: the encrypted tunnel traffic"

        limit rate 100/second burst 500 packets \
            log prefix "gw2-refused-in " level info comment "Log: everything else aimed at gw2"
        counter drop comment "Refuse everything else aimed at gw2"
    }

    # =======================================================================
    # 3. TRAFFIC gw2 STARTS ITSELF
    # =======================================================================
    chain output {
        type filter hook output priority filter; policy drop;

        oifname "lo" accept comment "gw2 talking to itself"
        ct state established,related accept comment "Answers to conversations already allowed"
        oifname "lan0" ip saddr $GW2_LAN ip daddr $JUMP01 tcp sport 22 \
            counter accept comment "Keeps Walter's open SSH session alive while this file loads"

        oifname "lan0" ip daddr $DC01 udp dport 53 counter accept comment "gw2: DNS from dc01"
        oifname "lan0" ip daddr $NTP01 udp dport 123 counter accept comment "gw2: time from ntp01"
        oifname "lan0" ip daddr $MIRROR01 tcp dport 443 counter accept comment "gw2: patches from mirror01"
        oifname "lan0" ip daddr $LOG01 tcp dport 6514 counter accept comment "gw2: logs to log01 over TLS"

        oifname "wan0" ip saddr $OUT_GW ip daddr { $TCB_PEER, $IRV_PEER } udp dport { 500, 4500 } \
            counter accept comment "X-01 bank and X-02 Irving: tunnel setup (IKE)"
        oifname "wan0" ip saddr $OUT_GW ip daddr { $TCB_PEER, $IRV_PEER } ip protocol esp \
            counter accept comment "X-01 bank and X-02 Irving: the encrypted tunnel traffic"

        limit rate 100/second burst 500 packets \
            log prefix "gw2-refused-out " level info comment "Log: anything else gw2 tries to send"
        counter drop comment "Refuse anything else gw2 tries to send"
    }

    # =======================================================================
    # 4. TRAFFIC PASSING THROUGH gw2
    #    Inbound rules show the inside address, because the translation in
    #    section 6 has already happened by the time a packet gets here.
    # =======================================================================
    chain forward {
        type filter hook forward priority filter; policy drop;

        ct state established,related accept comment "Answers, and the error messages that belong to them"
        ct state invalid limit rate 100/second burst 500 packets \
            log prefix "gw2-refused-state " level info comment "Log: packet from the middle of no known conversation"
        ct state invalid counter drop comment "Often means a route still points at the ASA, see note c at the top"

        # ----- 4a. Client SFTP, standard service, 192.0.2.68 port 22 -----
        iifname "wan0" oifname "dmz0" ip saddr 203.0.113.24 ip daddr $MFT02 tcp dport 22 \
            counter accept comment "C-104 Pecan Grove Federal Credit Union, SFTP"
        iifname "wan0" oifname "dmz0" ip saddr 203.0.113.48/29 ip daddr $MFT02 tcp dport 22 \
            counter accept comment "C-112 Northgate Pay, SFTP. They send from several machines in this block"
        iifname "wan0" oifname "dmz0" ip saddr 203.0.113.70 ip daddr $MFT02 tcp dport 22 \
            counter accept comment "C-115 Lakewood Community Credit Union, SFTP"
        # Lakewood also sent from 198.51.100.140 on Nov 18, 27 and 28, the nights .70 sent
        # nothing. The server log covers the last two and shows their own key and software.
        # It looks like their backup line. Isabella is asking them. If they say it is not
        # theirs, or have not answered by their night (December 15), delete the next rule
        # and load the file again.
        iifname "wan0" oifname "dmz0" ip saddr 198.51.100.140 ip daddr $MFT02 tcp dport 22 \
            counter accept comment "C-115 Lakewood, believed backup line. CONFIRM before Dec 15"
        iifname "wan0" oifname "dmz0" ip saddr 203.0.113.84 ip daddr $MFT02 tcp dport 22 \
            counter accept comment "C-118 Harwood Casualty Insurance, SFTP, quarterly"
        iifname "wan0" oifname "dmz0" ip saddr 203.0.113.97 ip daddr $MFT02 tcp dport 22 \
            counter accept comment "C-121 Bluebonnet Savings Bank, SFTP, once a year in January"
        iifname "wan0" oifname "dmz0" ip saddr 203.0.113.103 ip daddr $MFT02 tcp dport 22 \
            counter accept comment "C-123 Mustang Receivables Management, SFTP"
        # DFW Orthopedic changes internet provider on December 21 and moves here on
        # December 22, so their old address (203.0.113.110) is never needed on gw2.
        iifname "wan0" oifname "dmz0" ip saddr 203.0.113.142 ip daddr $MFT02 tcp dport 22 \
            counter accept comment "C-126 DFW Orthopedic Partners, SFTP, new address from Dec 21"
        iifname "wan0" oifname "dmz0" ip saddr 203.0.113.118 ip daddr $MFT02 tcp dport 22 \
            counter accept comment "C-128 Tarrant Valley Dental Plan, SFTP"
        iifname "wan0" oifname "dmz0" ip saddr 203.0.113.126 ip daddr $MFT02 tcp dport 22 \
            counter accept comment "C-130 Red Oak Municipal Utility District, SFTP"
        iifname "wan0" oifname "dmz0" ip saddr 203.0.113.131 ip daddr $MFT02 tcp dport 22 \
            counter accept comment "C-131 Rowlett Creek Community Management, SFTP, monthly"
        iifname "wan0" oifname "dmz0" ip saddr { 203.0.113.150, 203.0.113.151 } ip daddr $MFT02 tcp dport 22 \
            counter accept comment "C-134 Crestline Mortgage Servicing, SFTP. They use both in turn"
        iifname "wan0" oifname "dmz0" ip saddr 203.0.113.158 ip daddr $MFT02 tcp dport 22 \
            counter accept comment "C-137 Trinity Bend Municipal Court, SFTP"
        iifname "wan0" oifname "dmz0" ip saddr 203.0.113.166 ip daddr $MFT02 tcp dport 22 \
            counter accept comment "C-139 Silver Creek Gas Utilities, SFTP"
        iifname "wan0" oifname "dmz0" ip saddr 203.0.113.172 ip daddr $MFT02 tcp dport 22 \
            counter accept comment "C-142 Permian Basin Teachers Credit Union, SFTP"

        # ----- 4b. The two clients that have an SFTP address of their own -----
        # Contract BV-2024-0197, Exhibit C: nobody else may reach this address.
        iifname "wan0" oifname "dmz0" ip saddr { 203.0.113.10, 203.0.113.11 } ip daddr $MFT02_BVHP tcp dport 22 \
            counter accept comment "C-101 Brazos Valley Health Plan, SFTP on 192.0.2.69"
        # Old encryption, allowed by a signed exception only. Nobody else may reach it.
        # Remove this rule when the exception ends or Sunnybrook's new server is live.
        iifname "wan0" oifname "dmz0" ip saddr 203.0.113.37 ip daddr $MFT02_SUNNY tcp dport 22 \
            counter accept comment "C-107 Town of Sunnybrook, SFTP on 192.0.2.71, by exception"

        # ----- 4c. Caprock, FTP over TLS -----
        # The gateway cannot read the encrypted FTP commands, so the data ports are fixed.
        iifname "wan0" oifname "dmz0" ip saddr 203.0.113.61 ip daddr $MFT02 tcp dport 21 \
            counter accept comment "C-109 Caprock Electric Cooperative, FTPS commands"
        iifname "wan0" oifname "dmz0" ip saddr 203.0.113.61 ip daddr $MFT02 tcp dport $FTPS_DATA \
            counter accept comment "C-109 Caprock Electric Cooperative, FTPS file data"

        # ----- 4d. Proof approval portal: the only service open to everyone -----
        iifname "wan0" oifname "dmz0" ip daddr $PORTAL01 tcp dport 443 \
            counter accept comment "X-07 Portal, HTTPS, open to anyone"
        iifname "wan0" oifname "dmz0" ip daddr $PORTAL01 tcp dport 80 \
            counter accept comment "X-07 Portal, HTTP. portal01 only redirects it to HTTPS"

        # ----- 4e. DMZ to the server network: named services only -----
        iifname "dmz0" oifname "lan0" ip saddr { $MFT02, $PORTAL01 } ip daddr $DC01 udp dport 53 \
            counter accept comment "mft02 and portal01: DNS from dc01"
        iifname "dmz0" oifname "lan0" ip saddr { $MFT02, $PORTAL01 } ip daddr $NTP01 udp dport 123 \
            counter accept comment "mft02 and portal01: time from ntp01"
        iifname "dmz0" oifname "lan0" ip saddr { $MFT02, $PORTAL01 } ip daddr $MIRROR01 tcp dport 443 \
            counter accept comment "mft02 and portal01: patches from mirror01"
        iifname "dmz0" oifname "lan0" ip saddr { $MFT02, $PORTAL01 } ip daddr $LOG01 tcp dport 6514 \
            counter accept comment "mft02 and portal01: logs to log01 over TLS"
        iifname "dmz0" oifname "lan0" ip saddr $PORTAL01 ip daddr $TRACKDB tcp dport 1433 \
            counter accept comment "portal01: job status from trackdb (SQL Server)"
        iifname "dmz0" oifname "lan0" ip saddr $PORTAL01 ip daddr $COMPFS tcp dport 445 \
            counter accept comment "portal01: proof PDFs from the compfs share"
        iifname "dmz0" oifname "lan0" ip saddr $PORTAL01 ip daddr $DC01 tcp dport 636 \
            counter accept comment "portal01: user lookups on dc01 over LDAPS"

        # ----- 4f. Server network to the DMZ -----
        iifname "lan0" oifname "dmz0" ip saddr $INTAKE01 ip daddr $MFT02 tcp dport 22 \
            counter accept comment "intake01 collects client files from mft02 every five minutes"
        iifname "lan0" oifname "dmz0" ip saddr $JUMP01 ip daddr $MFT02 tcp dport 8022 \
            counter accept comment "Walter: admin SSH to mft02"
        iifname "lan0" oifname "dmz0" ip saddr $JUMP01 ip daddr $PORTAL01 tcp dport 22 \
            counter accept comment "Walter: admin SSH to portal01"
        iifname "lan0" oifname "dmz0" ip saddr $BACKUP01 ip daddr { $MFT02, $PORTAL01 } tcp dport 9102 \
            counter accept comment "backup01: nightly backup of mft02 and portal01"
        iifname "lan0" oifname "dmz0" ip saddr $MON01 ip daddr { $MFT02, $PORTAL01 } udp dport 161 \
            counter accept comment "mon01 polls mft02 and portal01 (SNMP)"

        # ----- 4g. Server network to the floor -----
        iifname "lan0" oifname "floor0" ip saddr $COMP01 ip daddr $PRESSES_5001 tcp dport 5001 \
            counter accept comment "comp01: print streams to presses 1 and 2"
        iifname "lan0" oifname "floor0" ip saddr $COMP01 ip daddr $PRESSES_9100 tcp dport 9100 \
            counter accept comment "comp01: print streams to cut-sheet printers 3 and 4"
        iifname "lan0" oifname "floor0" ip saddr $MON01 ip daddr $RGW_CONN udp dport 161 \
            counter accept comment "mon01 polls the Ridgeway connector (SNMP)"

        # ----- 4h. Floor to the server network -----
        iifname "floor0" oifname "lan0" ip saddr $FLOOR_PRINT ip daddr $COMPFS tcp dport 445 \
            counter accept comment "Presses and inserters: job and control files on compfs"
        iifname "floor0" oifname "lan0" ip saddr $INSERTERS ip daddr $TRACKDB tcp dport 1433 \
            counter accept comment "Inserters 1 and 2: piece tracking in trackdb"
        iifname "floor0" oifname "lan0" ip saddr $FLOOR_ALL ip daddr $DC01 udp dport 53 \
            counter accept comment "Floor machines: DNS from dc01"

… (the rest is in the original file)
```

## proftpd.conf

[Open the file](output/proftpd.conf) · CONF file, 4 KB

```
# proftpd.conf for mft02: FTP over TLS (FTPS) for Caprock Electric Cooperative
# Goes in /etc/proftpd/proftpd.conf. Replaces the November 25 draft.
#
# One client uses this service: Caprock, login caprock, from 203.0.113.61. They
# connect to 192.0.2.68 port 21, explicit FTPS, passive mode, TLS 1.2.
#
# Before December 15:
#   1. On Debian 12 the TLS module is in its own package:
#        apt install proftpd-mod-crypto
#   2. Check the file:  proftpd -t -c /etc/proftpd/proftpd.conf
#   3. Give Caprock a new password by phone. The old one has crossed the internet
#      unencrypted every business day, so treat it as known to others.
#   4. Check /etc/ssl/ccs/transfer.crt is for transfer.cedarcreststatement.com and
#      will not expire soon:
#        openssl x509 -in /etc/ssl/ccs/transfer.crt -noout -subject -ext subjectAltName -enddate

# The server will not start without TLS support. In the draft the TLS settings sat
# inside <IfModule>, which skips them silently if the module is missing and leaves a
# plain FTP server running. They are outside it now.
LoadModule                      mod_tls.c

ServerName                      "transfer.cedarcreststatement.com"
ServerIdent                     off
ServerType                      standalone
DefaultServer                   on
UseIPv6                         off
DefaultAddress                  172.20.10.21
SocketBindTight                 on
Port                            21

# The address mft02 tells the client to use for file data. The draft still had the
# old one (198.51.100.21), so every file would have gone to mft01's address.
MasqueradeAddress               192.0.2.68

# Data ports: exactly 50, the most Caprock's firewall group will open. The same
# numbers are in nftables.conf (FTPS_DATA) and in Caprock's notice. Change all three
# together or not at all.
PassivePorts                    61000 61049

User                            proftpd
Group                           nogroup
Umask                           027 027
MaxInstances                    30
TimeoutIdle                     600
TimeoutNoTransfer               600
TimeoutStalled                  300

DefaultRoot                     /srv/mft/%u
RequireValidShell               off
RootLogin                       off
UseReverseDNS                   off
AllowOverwrite                  on
AuthOrder                       mod_auth_unix.c

# Caprock only. Everyone else uses SFTP.
<Limit LOGIN>
  AllowUser                     caprock
  DenyAll
</Limit>

# Passive mode only. Caprock does not use active mode and the gateway would block it.
<Limit PORT EPRT>
  DenyAll
</Limit>

TLSEngine                       on
TLSLog                          /var/log/proftpd/tls.log
# TLS 1.0 and 1.1 removed (IT-021 section 3.2)
TLSProtocol                     TLSv1.2 TLSv1.3
TLSCipherSuite                  ECDHE+AESGCM:ECDHE+CHACHA20:DHE+AESGCM
TLSServerCipherPreference       on
# "on" means the login AND the files must be encrypted. The draft had "ctrl", which
# protects the login but lets the files themselves cross in the clear.
TLSRequired                     on
TLSRSACertificateFile           /etc/ssl/ccs/transfer.crt
TLSRSACertificateKeyFile        /etc/ssl/ccs/transfer.key
TLSCertificateChainFile         /etc/ssl/ccs/transfer-chain.crt
TLSVerifyClient                 off
# Kept from the draft. Many FTPS programs cannot reuse the TLS session for the data
# connection. The gateway and proftpd both still insist that file data comes from the
# same address as the login.
TLSOptions                      NoSessionReuseRequired

SystemLog                       /var/log/proftpd/proftpd.log
TransferLog                     /var/log/proftpd/xferlog
```

## ssh/sftp-bvhp.conf

[Open the file](output/ssh/sftp-bvhp.conf) · CONF file, 3 KB

```
# mft02: SFTP for Brazos Valley Health Plan, and nobody else
# Goes in /etc/ssh/sftp-bvhp.conf             Started by sftp@bvhp.service
#
# They connect to 192.0.2.69 port 22. gw2 sends them to 172.20.10.22 port 22.
#
# Why they have their own: contract BV-2024-0197, Exhibit C. Their address may offer
# only FIPS-approved algorithms, to anyone, and only their two addresses may reach it
# (C-2, C-3, C-4). The standard service offers Curve25519, Ed25519 and ChaCha20, which
# the contract forbids and Northgate Pay cannot work without. One service cannot
# satisfy both. The plan will scan this address in the first week after the move.
#
# Do not add an algorithm here that is not in section C-2 of the exhibit.
#
# Check it yourself before January 5. On mft02, run this and compare the four lists
# under "peer server KEXINIT proposal" with the ones below:
#     ssh -vv bvhp@172.20.10.22
# The same output has a later line, "server-sig-algs". OpenSSH 9.2 fills that one in
# with every key type it knows, Ed25519 included, and has no setting to shorten it.
# Logins with those keys are still refused here. If the plan's scan raises it, that
# is the answer to give them.

ListenAddress 172.20.10.22:22
AddressFamily inet
PidFile /run/sftp-bvhp.pid

AllowUsers bvhp

# --- Server keys: RSA 3072 and ECDSA P-256. No Ed25519 key here --------------
HostKey /etc/ssh/keys/ssh_host_ecdsa_key
HostKey /etc/ssh/keys/ssh_host_rsa_key
HostKeyAlgorithms ecdsa-sha2-nistp256,rsa-sha2-512,rsa-sha2-256

# --- Encryption: Exhibit C-2 only --------------------------------------------
KexAlgorithms ecdh-sha2-nistp256,ecdh-sha2-nistp384,ecdh-sha2-nistp521,diffie-hellman-group16-sha512,diffie-hellman-group18-sha512,diffie-hellman-group14-sha256
Ciphers aes256-gcm@openssh.com,aes128-gcm@openssh.com,aes256-ctr,aes192-ctr,aes128-ctr
MACs hmac-sha2-256-etm@openssh.com,hmac-sha2-512-etm@openssh.com,hmac-sha2-256,hmac-sha2-512

# --- Client keys --------------------------------------------------------------
PubkeyAuthentication yes
PubkeyAcceptedAlgorithms ecdsa-sha2-nistp256,ecdsa-sha2-nistp384,ecdsa-sha2-nistp521,rsa-sha2-512,rsa-sha2-256
CASignatureAlgorithms ecdsa-sha2-nistp256,ecdsa-sha2-nistp384,ecdsa-sha2-nistp521,rsa-sha2-512,rsa-sha2-256
RequiredRSASize 2048
AuthorizedKeysFile /etc/ssh/client_keys/%u
AuthenticationMethods publickey
PasswordAuthentication no
KbdInteractiveAuthentication no
HostbasedAuthentication no
PermitRootLogin no
UsePAM yes

# --- File transfer only, locked into /srv/mft/bvhp ----------------------------
Subsystem sftp internal-sftp
ForceCommand internal-sftp -l INFO
ChrootDirectory %h
DisableForwarding yes
PermitTTY no
PermitUserRC no

LoginGraceTime 60
ClientAliveInterval 120
ClientAliveCountMax 3

SyslogFacility AUTH
LogLevel VERBOSE
```

## ssh/sftp-standard.conf

[Open the file](output/ssh/sftp-standard.conf) · CONF file, 4 KB

```
# mft02: SFTP for every client except Brazos Valley Health Plan and Sunnybrook
# Goes in /etc/ssh/sftp-standard.conf         Started by sftp@standard.service
#
# Clients connect to 192.0.2.68 port 22. gw2 sends them to 172.20.10.21 port 22.
# intake01 connects straight to 172.20.10.21 port 22 to collect files.
#
# Settings follow our transmission standard IT-021, section 3.3: no SHA-1, no CBC,
# keys of 2048 bits or more, key logins only. Do not add an older setting here to
# help one client. It would apply to all of them. Ask for an exception instead and
# give that client an address of its own, the way Sunnybrook has one.

ListenAddress 172.20.10.21:22
AddressFamily inet
PidFile /run/sftp-standard.pid

# --- Who may log in ---------------------------------------------------------
# One login per client. A login that is not on this list is refused, whatever key
# it has. bvhp and sunnybrook are left out on purpose: they have their own services.
# caprock is left out because it uses FTPS (proftpd.conf).
AllowUsers pgfcu npay lwccu harwood bluebonnet mustang dfwortho tvdp romud rowlettcm crestline tbcourt silvercreek permtcu
# Our own collector. gw2 only lets it in from 10.40.20.15.
AllowUsers intake

# --- Server keys ------------------------------------------------------------
# A client picks the one it prefers. Their fingerprints go in the client notices.
HostKey /etc/ssh/keys/ssh_host_ed25519_key
HostKey /etc/ssh/keys/ssh_host_ecdsa_key
HostKey /etc/ssh/keys/ssh_host_rsa_key
HostKeyAlgorithms ssh-ed25519,ecdsa-sha2-nistp256,rsa-sha2-512,rsa-sha2-256

# --- Encryption -------------------------------------------------------------
# Who needs what, from the mft01 log of November 23 to December 2:
#   curve25519-sha256 and chacha20-poly1305   Northgate Pay speaks nothing else
#   curve25519-sha256@libssh.org              Red Oak and DFW Orthopedic (older name)
#   diffie-hellman-group14-sha256             Crestline has no other modern choice
#   ecdh-sha2-nistp256 with hmac-sha2-256     Pecan Grove
KexAlgorithms curve25519-sha256,curve25519-sha256@libssh.org,ecdh-sha2-nistp256,ecdh-sha2-nistp384,ecdh-sha2-nistp521,diffie-hellman-group16-sha512,diffie-hellman-group18-sha512,diffie-hellman-group-exchange-sha256,diffie-hellman-group14-sha256
Ciphers chacha20-poly1305@openssh.com,aes256-gcm@openssh.com,aes128-gcm@openssh.com,aes256-ctr,aes192-ctr,aes128-ctr
MACs hmac-sha2-256-etm@openssh.com,hmac-sha2-512-etm@openssh.com,hmac-sha2-256,hmac-sha2-512

# --- Client keys ------------------------------------------------------------
# "ssh-rsa" (the SHA-1 kind of RSA signature) is not accepted. An RSA key still works
# when the client's software signs with rsa-sha2-256 or rsa-sha2-512.
# Pecan Grove's software cannot do that, so it needs a new ECDSA key. Put the new
# public key in /etc/ssh/client_keys/pgfcu before December 15.
PubkeyAuthentication yes
PubkeyAcceptedAlgorithms ssh-ed25519,ecdsa-sha2-nistp256,ecdsa-sha2-nistp384,ecdsa-sha2-nistp521,rsa-sha2-512,rsa-sha2-256
CASignatureAlgorithms ssh-ed25519,ecdsa-sha2-nistp256,ecdsa-sha2-nistp384,ecdsa-sha2-nistp521,rsa-sha2-512,rsa-sha2-256
RequiredRSASize 2048
AuthorizedKeysFile /etc/ssh/client_keys/%u
AuthenticationMethods publickey
PasswordAuthentication no
KbdInteractiveAuthentication no
HostbasedAuthentication no
PermitRootLogin no
UsePAM yes

# --- File transfer only, each login locked into its own home folder -----------
# %h is the login's home: /srv/mft/<login> for a client, /srv/mft for intake.
# That folder and the ones above it must belong to root and not be writable by
# anyone else, or sshd closes the connection straight after login.
Subsystem sftp internal-sftp
ForceCommand internal-sftp -l INFO
ChrootDirectory %h
DisableForwarding yes
PermitTTY no
PermitUserRC no

LoginGraceTime 60
ClientAliveInterval 120
ClientAliveCountMax 3

# VERBOSE records which key was used for each login
SyslogFacility AUTH
LogLevel VERBOSE
```

## ssh/sftp-sunnybrook.conf

[Open the file](output/ssh/sftp-sunnybrook.conf) · CONF file, 2 KB

```
# mft02: SFTP for Town of Sunnybrook Water Utilities, and nobody else
# Goes in /etc/ssh/sftp-sunnybrook.conf       Started by sftp@sunnybrook.service
#
#   *** EXCEPTION UNDER IT-021 SECTION 4. DO NOT START THIS SERVICE UNTIL ***
#   ***   1. Olivia Ortiz has signed the exception, and                   ***
#   ***   2. Sunnybrook's files arrive encrypted with our PGP key.        ***
#   *** Planned start December 15, 2026. Stop it by March 15, 2027       ***
#   *** unless the exception has been renewed (once, June 13 at latest). ***
#
# They connect to 192.0.2.71 port 22. gw2 sends them to 172.20.10.23 port 22.
#
# Their server runs OpenSSH 5.3 (Red Hat 6) until the week of April 19, 2027. It has
# three gaps against section 3.3, and those three are all that is loosened here:
#   1. it only checks our server key with ssh-rsa (an RSA signature using SHA-1)
#   2. it only signs in with ssh-rsa as well
#   3. its best integrity check is hmac-sha1
# Key exchange and cipher meet the standard. No CBC, RC4, MD5 or SHA-1 key exchange.
#
# When their new server is live: move them to the standard service, then
#   systemctl disable --now sftp@sunnybrook
# and delete this file and their rule in section 4b of nftables.conf.

ListenAddress 172.20.10.23:22
AddressFamily inet
PidFile /run/sftp-sunnybrook.pid

AllowUsers sunnybrook

HostKey /etc/ssh/keys/ssh_host_rsa_key
# EXCEPTION 1 of 3
HostKeyAlgorithms ssh-rsa

# These two lines meet the standard
KexAlgorithms diffie-hellman-group-exchange-sha256
Ciphers aes256-ctr,aes192-ctr,aes128-ctr
# EXCEPTION 3 of 3
MACs hmac-sha1

PubkeyAuthentication yes
# EXCEPTION 2 of 3
PubkeyAcceptedAlgorithms ssh-rsa
RequiredRSASize 2048
AuthorizedKeysFile /etc/ssh/client_keys/%u
AuthenticationMethods publickey
PasswordAuthentication no
KbdInteractiveAuthentication no
HostbasedAuthentication no
PermitRootLogin no
UsePAM yes

# --- File transfer only, locked into /srv/mft/sunnybrook ----------------------
Subsystem sftp internal-sftp
ForceCommand internal-sftp -l INFO
ChrootDirectory %h
DisableForwarding yes
PermitTTY no
PermitUserRC no

LoginGraceTime 60
ClientAliveInterval 120
ClientAliveCountMax 3

SyslogFacility AUTH
LogLevel VERBOSE
```

## ssh/sftp@.service

[Open the file](output/ssh/sftp%40.service) · SERVICE file, 2 KB

```
# mft02: starts the client SFTP services. One file runs all three.
# Goes in /etc/systemd/system/sftp@.service
#
# Install, as root on mft02 (your own SSH on port 8022 is separate and not touched):
#   1. Copy the three sftp-*.conf files to /etc/ssh/ and this file to
#      /etc/systemd/system/
#   2. Check every file. No output means it is good:
#        for s in standard bvhp sunnybrook; do /usr/sbin/sshd -t -f /etc/ssh/sftp-$s.conf; done
#   3. Check the length of every client key. RSA must be 2048 or more:
#        for k in /etc/ssh/client_keys/*; do echo $k; ssh-keygen -lf $k; done
#   4. systemctl daemon-reload
#      systemctl enable --now sftp@standard sftp@bvhp
#   5. On December 15, once the exception is signed:
#        systemctl enable --now sftp@sunnybrook
#   6. Confirm what is listening:  ss -ltnp | grep ':22 '
#
# Fingerprints of the new server keys, for Isabella's notices (Monday, December 7).
# Run it twice. The second form is the one older client software shows:
#   for k in ed25519 ecdsa rsa; do ssh-keygen -lf /etc/ssh/keys/ssh_host_${k}_key.pub; done
#   for k in ed25519 ecdsa rsa; do ssh-keygen -E md5 -lf /etc/ssh/keys/ssh_host_${k}_key.pub; done

[Unit]
Description=Client SFTP service (%i)
After=network-online.target
Wants=network-online.target

[Service]
Type=exec
# The same folder your admin SSH uses. "Preserve" keeps it there if one of these stops.
RuntimeDirectory=sshd
RuntimeDirectoryMode=0755
RuntimeDirectoryPreserve=yes
ExecStartPre=/usr/sbin/sshd -t -f /etc/ssh/sftp-%i.conf
ExecStart=/usr/sbin/sshd -D -f /etc/ssh/sftp-%i.conf
ExecReload=/usr/sbin/sshd -t -f /etc/ssh/sftp-%i.conf
ExecReload=/bin/kill -HUP $MAINPID
KillMode=process
Restart=on-failure
RestartSec=10s

[Install]
WantedBy=multi-user.target
```

## swanctl.conf

[Open the file](output/swanctl.conf) · CONF file, 6 KB

```
# ccs-gw2: the two VPN tunnels, Trinity Commerce Bank and the Irving plant
# Goes in /etc/swanctl/conf.d/ccs.conf   (strongSwan 5.9.8)
#
#   chmod 600 /etc/swanctl/conf.d/ccs.conf      it will hold the shared keys
#   swanctl --load-all                          load it
#   swanctl --list-conns                        what is configured
#   swanctl --list-sas                          what is up right now
#   swanctl --initiate --child irving           bring one up by hand
#
# Two things to fill in at the bottom, marked REPLACE. Make each key new. Do not
# reuse the ASA's. Never put either one in email, a ticket or the project share.
#
# Tunnels come up when traffic needs them, from either side ("trap"), and while one
# is down the traffic waits. If strongSwan itself is stopped, section 5 of
# nftables.conf stops the traffic from leaving unencrypted.
#
# Routes: what goes into a tunnel has to reach gw2 first. On each move night point
# these at 10.40.0.2 on the core switch, and on intake01 where it has its own route:
#     10.70.0.0/24     Irving     December 8
#     10.188.4.0/24    the bank   January 12

connections {

    # -----------------------------------------------------------------------
    # X-01 Trinity Commerce Bank.  Moves Tuesday, January 12, 2027
    # Every value is from their form, request 26-3381 (NS-114 rev 9). It has to
    # match exactly. Their engineer is on the line 8:00 to 10:00 PM Central.
    # -----------------------------------------------------------------------
    tcb {
        version = 2                                  # IKEv2 only (form 2.1)
        local_addrs  = 192.0.2.66                    # gw2, our new peer address
        remote_addrs = 203.0.113.225                 # the bank's gateway
        # Form 2.2, 2.3, 2.4: AES-256-GCM, PRF SHA-384, group 20
        proposals = aes256gcm16-prfsha384-ecp384
        # Form 2.5: 28,800 seconds in all. Renewal starts an hour before that.
        rekey_time = 25200s
        over_time  = 3600s
        reauth_time = 0s
        dpd_delay = 30s                              # form 2.6: 30 seconds or less
        mobike = no
        unique = replace

        local {
            auth = psk
            id = 192.0.2.66                          # form 1.3: same as peer address
        }
        remote {
            auth = psk
            id = 203.0.113.225
        }

        # One child for each pair of hosts, as the form asks (3.4). No subnets.
        # 192.168.244.10 is intake01 as the bank sees it. gw2 translates it.
        # The bank drops anything that arrives from a 10.40 address.
        children {
            tcb-sftp {                               # intake01 -> their SFTP server
                local_ts  = 192.168.244.10/32
                remote_ts = 10.188.4.20/32
                esp_proposals = aes256gcm16-ecp384   # form 3.1, 3.2
                life_time  = 3600s                   # form 3.3
                rekey_time = 3240s
                rekey_bytes = 0                      # no volume limit
                mode = tunnel
                start_action = trap
                close_action = trap
                dpd_action = trap
            }
            tcb-connectdirect {                      # their Connect:Direct and monitor -> intake01
                local_ts  = 192.168.244.10/32
                remote_ts = 10.188.4.21/32
                esp_proposals = aes256gcm16-ecp384
                life_time  = 3600s
                rekey_time = 3240s
                rekey_bytes = 0
                mode = tunnel
                start_action = trap
                close_action = trap
                dpd_action = trap
            }
        }
    }

    # -----------------------------------------------------------------------
    # X-02 Irving plant.  Moves Tuesday, December 8, 2026
    # Set the FortiGate to match:
    #   Remote gateway  192.0.2.66      IKE version 2
    #   Phase 1         AES256GCM, PRF SHA384, DH group 20, 28800 seconds
    #   Phase 2         AES256GCM, PFS on, DH group 20, 3600 seconds
    #   Local ID        198.51.100.210 (type: address)
    #   Dead peer detection  on, every 30 seconds
    #   Phase 2 selectors    local 10.70.0.0/24, remote 10.40.0.0/16
    # -----------------------------------------------------------------------
    irving {
        version = 2
        local_addrs  = 192.0.2.66
        remote_addrs = 198.51.100.210
        proposals = aes256gcm16-prfsha384-ecp384
        rekey_time = 25200s
        over_time  = 3600s
        reauth_time = 0s
        dpd_delay = 30s
        mobike = no
        unique = replace

        local {
            auth = psk
            id = 192.0.2.66
        }
        remote {
            auth = psk
            id = 198.51.100.210
        }

        # The whole networks go in the tunnel, the same as today. Which machines may
        # talk to which is decided in section 4k of nftables.conf.
        children {
            irving {
                local_ts  = 10.40.0.0/16
                remote_ts = 10.70.0.0/24
                esp_proposals = aes256gcm16-ecp384
                life_time  = 3600s
                rekey_time = 3240s
                rekey_bytes = 0
                mode = tunnel
                start_action = trap
                close_action = trap
                dpd_action = trap
            }
        }
    }
}

secrets {
    # Bank: 40 characters, agreed with David Wang by phone, never by email (form 1.4)
    ike-tcb {
        id-us   = 192.0.2.66
        id-bank = 203.0.113.225
        secret = "REPLACE_WITH_40_CHARACTER_KEY_AGREED_WITH_BANK_BY_PHONE"
    }
    # Irving: make one with "openssl rand -base64 30" and type it into the FortiGate
    ike-irving {
        id-us     = 192.0.2.66
        id-irving = 198.51.100.210
        secret = "REPLACE_WITH_NEW_KEY_FOR_IRVING"
    }
}
```
