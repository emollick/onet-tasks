# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## STD-06\_Connection\_Schedule.xlsx

[Open the file](output/STD-06_Connection_Schedule.xlsx) · Excel workbook, 18 KB

**Sheet: Schedule**

| STD-06 connection schedule |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Switch-over: Wednesday, June 24, 2026, 7:00 pm to 11:00 pm |   |   |   |   |   |   |   |   |   |   |
| One row for each connection on Otis’s list of February 6, 2026. “What the partner has to do” is worded so it can go straight into a letter. Letters go out Monday, March 16. |   |   |   |   |   |   |   |   |   |   |
| ID | Partner | In short | What has to change | What the partner has to do | What FLSS does | Who has to do it | Done by | Sign-in key has to be replaced by | Contract notice, and when it runs out from March 16 | March 16 letter to |
| C-01 | Smoky Vale Federal Credit Union | Nothing to do | Nothing. | Nothing. Your program should connect on June 24 exactly as it does today. | Nothing for this partner. | Nobody | Nothing due | 2027-09-18 | 60 days: May 15 | Smoky Vale FCU |
| C-02 | Corvane Data Systems (for Holston Bend CU and Powell Station CU) | New key later | Sign-in key is from May 2022 and has to be replaced. Nothing changes for June 24. | Nothing for June 24. By December 31, 2026, make a new sign-in key of the type Ed25519. Email us the public half and keep the private half to yourself. We will call to confirm it. Then send us a test file with the new key. | Load the new key, confirm the test file, remove the old key. | Corvane, then Otis | 2026-12-31 | 2026-12-31 | 30 days for both credit unions: April 15 | Three letters: Corvane Data Systems, Holston Bend CU, Powell Station CU |
| C-03 | Cumberland Crest Community Credit Union | New key later | Sign-in key is from August 2021 and has to be replaced. Nothing changes for June 24. | Nothing for June 24. Between June 15 and December 31, 2026, make a new sign-in key of the type Ed25519. Email us the public half and keep the private half to yourself. We will call to confirm it. Then send us a test file with the new key. | Load the new key, confirm the test file, remove the old key. Not before June 15: their contract covers changes to keys as well. | Cumberland Crest, then Otis | 2026-12-31 | 2026-12-31 | 90 days: June 14. This is the longest, and it sets the switch-over date. | Cumberland Crest Community CU |
| C-04 | Tellico Shores Bank | Nothing to do | Nothing. (Our OpenPGP key changes in December; see the note below the table.) | Nothing. Your program should connect on June 24 exactly as it does today. | Nothing for June 24. | Nobody | Nothing due | 2027-02-12 | 60 days: May 15 | Tellico Shores Bank |
| C-05 | Clinch River Employees Credit Union | New key later | Nothing for June 24. Their contract and our standard both cap a key at 24 months, so this one is next due November 13, 2026. | Nothing for June 24. Your program should connect on June 24 exactly as it does today. Your sign-in key reaches two years on November 13, 2026. We will contact you in the fall to replace it. | Load the new key by November 13. | Clinch River, then Otis | 2026-11-13 | 2026-11-13 | 60 days: May 15 | Clinch River Employees CU |
| C-06 | Blount Foothills Federal Credit Union | New key | Their WinSCP (5.13.4, from 2018) signs in with their old RSA key in a way we are turning off. A new type of key fixes it. | Make a new sign-in key of the type Ed25519. The PuTTYgen tool that comes with your WinSCP can do this. Email us the public half and keep the private half to yourself. We will call to confirm it. Then send us a test file with the new key. Please finish by June 24, 2026, when the old key stops … | Load the new key beside the old one, confirm the test file, remove the old key on June 24. | Blount Foothills, then Otis | 2026-06-24 | 2026-06-24 | 30 days: April 15 | Blount Foothills FCU |
| C-07 | Hiwassee Teachers Credit Union | New key in place of password | They sign in with a password alone. A key is required. | From June 24, 2026 you will sign in with a key and no longer with a password. Make a new sign-in key of the type Ed25519. Email us the public half and keep the private half to yourself. We will call to confirm it. Then send us a test file with the new key. Please finish by June 24, 2026, when the … | Load the key, confirm the test file, turn the password off on June 24. | Hiwassee Teachers, then Otis | 2026-06-24 | 2026-06-24 | 30 days: April 15 | Hiwassee Teachers CU |
| C-08 | Lenoir Crossing Savings Bank | New key and a small script change | Their Python script signs in with an old RSA key in a way we are turning off. | Ask the person who looks after your Python transfer script to make a new sign-in key of the type Ed25519 and point the script at it. The script may need a small change, because it uses an RSA key today. Email us the public half and keep the private half to yourself. We will call to confirm it. Then … | Load the new key beside the old one, confirm the test file, remove the old key on June 24. | Lenoir Crossing’s IT person, then Otis | 2026-06-24 | 2026-06-24 | 45 days: April 30 | Lenoir Crossing Savings Bank |
| C-09 | Sweet Creek Bank &amp; Trust | New key later | Sign-in key is from December 2023 and will be past 24 months. Nothing changes for June 24. (Our OpenPGP key changes in December; see the note below the table.) | Nothing for June 24. By December 31, 2026, make a new sign-in key of the type Ed25519. Email us the public half and keep the private half to yourself. We will call to confirm it. Then send us a test file with the new key. | Load the new key, confirm the test file, remove the old key. | Sweet Creek, then Otis | 2026-12-31 | 2026-12-31 | 60 days: May 15 | Sweet Creek Bank &amp; Trust |
| C-10 | Watauga Postal Employees Credit Union | New key | Their RSA 1024 key, from 2016, is too short to stay. | Make a new sign-in key of the type Ed25519. Your WinSCP is recent enough and can do this. Email us the public half and keep the private half to yourself. We will call to confirm it. Then send us a test file with the new key. Please finish by June 24, 2026, when the old key stops working. | Load the new key beside the old one, confirm the test file, remove the old key on June 24. | Watauga Postal, then Otis | 2026-06-24 | 2026-06-24 | 30 days: April 15 | Watauga Postal Employees CU |
| C-11 | Norris Lake Electric Cooperative | Accept our new server key; new key later | Their program checks the server key we are replacing, so they have to accept the new one. It will pick the new algorithms without a change. Separately, their sign-in key is from March 2023 and has to be replaced by December 31. | On June 24, 2026 our server’s key changes. The first time your program connects after that, it may say the server’s key is different, or stop. Check the new key against the RSA code in this letter and accept it. You do not need new software. By December 31, 2026, also make a new sign-in key (RSA … | Be on hand the morning of June 25 in case their daily file stops. Load the new sign-in key when it comes. | Norris Lake, then Otis | 2026-06-24 | 2026-12-31 | 30 days: April 15 | Norris Lake Electric Cooperative |
| C-12 | Upper Nolichucky Utility District | New software and new key | Their PuTTY (0.63, from 2013) cannot connect once the old settings are off. No setting will fix it. | Install the current version of PuTTY, including its psftp program, in place of version 0.63. Make a new sign-in key of the type Ed25519 with its PuTTYgen tool. Email us the public half and keep the private half to yourself. We will call to confirm it. Then send us a test file with the new key. Run … | Load the new key beside the old one, confirm the test file, remove the old key on June 24. | Upper Nolichucky, then Otis | 2026-06-24 | 2026-06-24 | None in contract | Upper Nolichucky Utility District |
| C-13 | Emory Gap Water Utility | Exception to August 31 | They cannot change until their new billing release, in the week of August 17. Until then they run on a separate service. | Nothing for June 24. Your program should connect on June 24 exactly as it does today. When your new billing release goes in (week of August 17, 2026), ask the vendor to set up a new sign-in key: Ed25519, or RSA 3072 bits or more if the program has no Ed25519. Email us the public half and keep the … | Set up the separate service May 13. Test the new release the week of August 17. Move them to the main service Wednesday, August 26. The exception ends August 31. | Otis now; Emory Gap and its software vendor in August | 2026-08-31 | 2026-08-31 | 30 days: April 15 | Emory Gap Water Utility |
| C-14 | Big Creek Gas Utility District | Key as well as password | They have no fixed internet address, so they need a key and a password together. | From June 24, 2026 you will sign in with two things: a key and a new password. Make a new sign-in key of the type Ed25519. Email us the public half and keep the private half to yourself. We will call to confirm it. Then send us a test file with the new key. We will give you the new password by … | Load the key, give the password by phone, require both from June 24. | Big Creek Gas, then Otis | 2026-06-24 | 2026-06-24 | None in contract | Big Creek Gas Utility District |
| C-15 | City of Dutch Valley, Finance Dept. | New key before the fall run | Sign-in key is from August 2022 and has to be replaced. Their login is off until the September run, so the key is best done before it goes back on. Nothing changes for June 24. | Nothing for June 24. Before your September 2026 property tax run, make a new sign-in key of the type Ed25519. Your WinSCP can do this. Email us the public half and keep the private half to yourself. We will call to confirm it. Then send us a test file with the new key. Please do this by August 26, … | Load the new key, turn the login back on, confirm the test file. The rule allows until December 31, but their only run is September to October. | Dutch Valley Finance, then Otis | 2026-08-26 | 2026-12-31 | 30 days: April 15 | City of Dutch Valley, Finance Dept. |
| C-16 | French Broad Orthopaedic Billing | New key | Their program (JSch 0.1.54) signs in with an old RSA key in a way we are turning off. It is too old for Ed25519 but can use ECDSA. | Ask whoever looks after your billing program to make a new sign-in key of the type ECDSA P-256, saved in PEM format. Your current program can use it. Email us the public half and keep the private half to yourself. We will call to confirm it. Then send us a test file with the new key. Please finish … | Load the new key beside the old one, confirm the test file, remove the old key on June 24. | French Broad and its software person, then Otis | 2026-06-24 | 2026-06-24 | 30 days: April 15 | French Broad Orthopaedic Billing |
| C-17 | Cherokee Bluff Medical Group | Exception to September 30 | They cannot change until their new practice system goes live on Monday, September 14. Until then they run on a separate service. | Nothing for June 24. Your program should connect on June 24 exactly as it does today. When your new practice system goes live (September 14, 2026), ask the vendor to set up a new sign-in key: Ed25519, or RSA 3072 bits or more if the program has no Ed25519. Email us the public half and keep the … | Set up the separate service May 13. Test the new system the week of September 14. Move them to the main service and close the separate one Wednesday, September 23. The exception ends September 30. | Otis now; Cherokee Bluff and its software vendor in September | 2026-09-30 | 2026-09-30 | None in contract | Cherokee Bluff Medical Group |
| C-18 | Kingston Pike Anesthesia Billing | New key and a password | They have no fixed internet address, so they need a password as well as the key. Their key is also past 24 months, so do it on the same call. | From June 24, 2026 you will sign in with two things: your key and a password. Make a new sign-in key of the type Ed25519. Email us the public half and keep the private half to yourself. We will call to confirm it. Then send us a test file with the new key. We will give you the password by phone, to … | Load the new key, give the password by phone, require both from June 24. | Kingston Pike, then Otis | 2026-06-24 | 2026-06-24 | 30 days: April 15 | Kingston Pike Anesthesia Billing |
| C-19 | Alcoa Highway Imaging Associates | Nothing to do | Nothing. | Nothing. Your program should connect on June 24 exactly as it does today. | Nothing for this partner. | Nobody | Nothing due | 2027-03-06 | 45 days: April 30 | Alcoa Highway Imaging Associates |
| C-20 | Cedar Bluff Property Management | New software and new key | FTPS is being turned off. They move to SFTP with a key. | We are closing the FTPS connection you use now. Install a current SFTP program in place of WS\_FTP 7.5. WinSCP is free and will do. Make a new sign-in key of the type Ed25519. Email us the public half and keep the private half to yourself. We will call to confirm it. Then send us a test file with … | Set up the cbpm login on SFTP, load the key, open port 22 to their address, confirm the test file. Turn FTPS off June 24. | Cedar Bluff, then Otis | 2026-06-24 | 2026-06-24 | None in contract | Cedar Bluff Property Management |
| C-21 | Ridgeline Auto Finance | Close | Contract ended June 30, 2025 but the login still works. Remove it. | Nothing. No letter. | Remove the ridgeauto login, its key, its firewall rule and any files left in its folder. February 25 is the last change window this month. | Otis | 2026-02-25 | Close now | Contract ended | No letter |
| C-22 | Loudon Ridge HOA Services | Key as well as password | They have no fixed internet address, so they need a key and a password together. | From June 24, 2026 you will sign in with two things: a key and a new password. Make a new sign-in key of the type Ed25519. Your WinSCP can do this. Email us the public half and keep the private half to yourself. We will call to confirm it. Then send us a test file with the new key. We will give you … | Load the key, give the password by phone, require both from June 24. | Loudon Ridge, then Otis | 2026-06-24 | 2026-06-24 | None in contract | Loudon Ridge HOA Services |
| V-01 | Postal Address Direct | Move to SFTP with a key | We send to them by FTPS with a password. Both go. They already run SFTP with keys. | Give us the address and login name for your SFTP server. Load the public key we send you. Read us your server key’s fingerprint by phone. Turn off our old password login after June 24, 2026. | Make a key, send them the public half, check their server meets Table 1, test, move the daily job over, remove the FTPS job. | Otis starts; Postal Address Direct loads the key | 2026-06-24 | 2026-06-24 | No contract terms supplied | No client letter. Otis contacts them. |
| V-02 | ClearPane eStatements | New key later | Our sign-in key is from June 2021 and has to be replaced. For June 24, we change settings at our end only. | Nothing for June 24. By December 31, 2026, load the new public key we send you and remove the old one. | June 24: install the new outbound settings and test. By December 31: make a new key, send the public half, switch over, delete the old key. | Otis; ClearPane loads the key | 2026-12-31 | 2026-12-31 | No contract terms supplied | No client letter. Otis contacts them. |
| V-03 | Piedmont Print Recovery | New key | Their server (OpenSSH 6.6.1) only accepts our old RSA key in a way we are turning off. A new type of key works with the server they have. | Load the new public key we send you (Ed25519) and remove the old one by June 24, 2026. Read us your server key’s fingerprint by phone. We also suggest updating your SFTP server, which dates from 2014. | Make a key, send them the public half, confirm their fingerprint and turn server checking on, test. Keep OpenPGP on the files, and ask for the length and date of the OpenPGP key they use. | Otis starts; Piedmont loads the key | 2026-06-24 | 2026-06-24 | No contract terms supplied | No client letter. Otis contacts them. |
| W-01 | Upload portal | Nothing to do | Nothing for the people who use it. It is already TLS 1.2 and 1.3 only, with a password and an authenticator app. | Nothing. | Compare the encryption list, file deletion and logs with STD-06, A.7 by June 24. | Otis (check only) | Nothing due | No key | Not affected | No letter |
| Colors in the third column: orange, the partner has to act by June 24; yellow, a new key by the date shown; purple, an exception; green, nothing for June 24; gray, to be closed. |   |   |   |   |   |   |   |   |   |   |
| OpenPGP: C-04 and C-09 encrypt files with our OpenPGP key, which expires January 13, 2027. Otis replaces it in the December 23, 2026 window. Both contracts give 60 days’ notice, so those two letters go by October 23, 2026. |   |   |   |   |   |   |   |   |   |   |
| December 31: the last open change window before that date is Wednesday, December 23. |   |   |   |   |   |   |   |   |   |   |

**Sheet: For the letters**

| Facts every letter needs |   |
|---|---|
| Switch-over | Wednesday, June 24, 2026, 7:00 pm to 11:00 pm Eastern. Please do not send files during those hours. |
| Mail date | Monday, March 16, 2026. The last mail date that still keeps June 24 is March 25. After that, the 90-day notice would run past it and the next open window is July 22. |
| How many letters | 23, for 21 client connections. Corvane’s connection (C-02) takes three, because the contracts are with the two credit unions. No letter for Ridgeline (contract ended) or portal users (not affected). Otis contacts the three vendors. |
| Our server | sftp.flssmail.com, port 22. The address and port do not change, except for Cedar Bluff, who moves from port 990. |
| Not ready by June 24? | The connection is paused until they are. They can use the upload portal in the meantime. We cannot turn the old settings back on for one partner. |
| Sending us a key | Only the public half, by email. Never the private half. We call to confirm it, on the number we already have. |
| Passwords | By phone only (C-14, C-18, C-22). |
| Codes (fingerprints) of our server’s keys |   |
| RSA (new on June 24) | OTIS TO SUPPLY BY FRIDAY, MARCH 13. The new key has not been made yet. |
| ECDSA (not changing) | SHA256:UeiCx+74d+hbWuyY8fT6kqgVNwN8h9K4AYQpJVR+lB0 |
| Ed25519 (not changing) | SHA256:nBYj8NOOKOlZTy7zGn7JCSkcT9sFp3fczS6Tan9AYBE |
| Who will notice | C-11 will see the new RSA key. C-16 will see our ECDSA key for the first time. C-12 and C-20 will see our server’s key for the first time in their new programs. Everyone else already uses the ECDSA or Ed25519 key and should see no difference. C-13 and C-17 stay on the old RSA key until their own … |
| How June 24 was set |   |
| Longest notice | 90 days, Cumberland Crest Community CU, section 4.3. |
| Runs out | Sunday, June 14, 2026, counted from March 16. |
| June 10 window | Too early. |
| June 24 window | The first regular window after June 14. It is clear of month-end: the June freeze starts June 29. |
| All notice periods | 30 days: April 15. 45 days: April 30. 60 days: May 15. 90 days: June 14. |

**Sheet: Technical check**

| Technical check for Otis |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| What each SFTP connection will use after June 24, worked out from what the partner’s software offers (debug logs, February 2 to 6) and the lists in STD-06, Table 1. |   |   |   |   |   |   |   |   |   |   |   |
| ID | Partner | Software today | Key exchange after | Host key after | Cipher after | Integrity after | Sign-in key today | Installed | 24 months on | Past 24 months on April 1? | Result with the software and key they have today |
| C-01 | Smoky Vale Federal Credit Union | OpenSSH\_9.6 | sntrup761x25519-sha512@openssh.com | ssh-ed25519 | aes128-ctr | hmac-sha2-256-etm@openssh.com | Ed25519 | 2025-09-18 | 2027-09-18 | No | Works. Moves from ChaCha20 to AES without a change. |
| C-02 | Corvane Data Systems | OpenSSH\_8.7 | curve25519-sha256 | ecdsa-sha2-nistp256 | aes256-gcm@openssh.com | (built in) | RSA 4096 | 2022-05-11 | 2024-05-11 | Yes | Works. |
| C-03 | Cumberland Crest Community Credit Union | WinSCP\_release\_6.3.5 | curve25519-sha256 | ssh-ed25519 | aes256-ctr | hmac-sha2-256 | RSA 2048 | 2021-08-03 | 2023-08-03 | Yes | Works. |
| C-04 | Tellico Shores Bank | GoAnywhere7.4.1 | curve25519-sha256 | ssh-ed25519 | aes256-gcm@openssh.com | (built in) | RSA 4096 | 2025-02-12 | 2027-02-12 | No | Works. |
| C-05 | Clinch River Employees Credit Union | OpenSSH\_9.3 | sntrup761x25519-sha512@openssh.com | ssh-ed25519 | aes128-ctr | hmac-sha2-256-etm@openssh.com | Ed25519 | 2024-11-13 | 2026-11-13 | No | Works. Moves from ChaCha20 to AES without a change. |
| C-06 | Blount Foothills Federal Credit Union | WinSCP\_release\_5.13.4 | curve25519-sha256@libssh.org | ssh-ed25519 | aes256-ctr | hmac-sha2-256 | RSA 2048 | 2019-02-25 | 2021-02-25 | Yes | Connects, but sign-in fails: RSA with SHA-1. Needs a new key. |
| C-07 | Hiwassee Teachers Credit Union | FileZilla\_3.66.5 | sntrup761x25519-sha512@openssh.com | ssh-ed25519 | aes256-gcm@openssh.com | (built in) | None | n/a | n/a | n/a | Connects, but sign-in fails: password alone. |
| C-08 | Lenoir Crossing Savings Bank | paramiko\_2.4.2 | ecdh-sha2-nistp256 | ssh-ed25519 | aes128-ctr | hmac-sha2-256 | RSA 2048 | 2020-10-07 | 2022-10-07 | Yes | Connects, but sign-in fails: RSA with SHA-1. Needs a new key. |
| C-09 | Sweet Creek Bank &amp; Trust | OpenSSH\_8.0 | curve25519-sha256 | ecdsa-sha2-nistp256 | aes128-ctr | hmac-sha2-256-etm@openssh.com | ECDSA P-256 | 2023-12-06 | 2025-12-06 | Yes | Works. Moves from ChaCha20 to AES without a change. |
| C-10 | Watauga Postal Employees Credit Union | WinSCP\_release\_6.1.2 | curve25519-sha256 | ssh-ed25519 | aes256-ctr | hmac-sha2-256 | RSA 1024 | 2016-04-19 | 2018-04-19 | Yes | Would work, but the key is RSA 1024 and is removed. |
| C-11 | Norris Lake Electric Cooperative | SecureBlackbox.16 | diffie-hellman-group-exchange-sha256 | rsa-sha2-256 | aes256-ctr | hmac-sha2-256 | RSA 3072 | 2023-03-14 | 2025-03-14 | Yes | Works. Prefers the old algorithms today but also offers allowed ones. Checks the RSA host key, which is replaced. |
| C-12 | Upper Nolichucky Utility District | PuTTY\_Release\_0.63 | diffie-hellman-group-exchange-sha256 | none in common | aes256-ctr | hmac-sha2-256 | RSA 2048 | 2018-07-30 | 2020-07-30 | Yes | Fails: offers only ssh-rsa and ssh-dss host keys. Needs new software. |
| C-13 | Emory Gap Water Utility | SecureBlackbox.8 | diffie-hellman-group14-sha1 | ssh-rsa | aes256-ctr | hmac-sha1 | RSA 2048 | 2017-11-08 | 2019-11-08 | Yes | Fails on the main service. Values shown are for the separate service. |
| C-14 | Big Creek Gas Utility District | FileZilla\_3.67.0 | sntrup761x25519-sha512@openssh.com | ssh-ed25519 | aes256-gcm@openssh.com | (built in) | None | n/a | n/a | n/a | Connects, but sign-in fails: no key. |
| C-15 | City of Dutch Valley, Finance Dept. | WinSCP\_release\_5.21.8 | curve25519-sha256 | ssh-ed25519 | aes256-ctr | hmac-sha2-256 | RSA 2048 | 2022-08-29 | 2024-08-29 | Yes | Works. |
| C-16 | French Broad Orthopaedic Billing | JSCH-0.1.54 | ecdh-sha2-nistp256 | ecdsa-sha2-nistp256 | aes128-ctr | hmac-sha2-256 | RSA 2048 | 2021-01-12 | 2023-01-12 | Yes | Connects, but sign-in fails: RSA with SHA-1. No Ed25519 in this version, so ECDSA P-256. |
| C-17 | Cherokee Bluff Medical Group | 1.82\_sshlib GlobalSCAPE | diffie-hellman-group14-sha1 | ssh-rsa | aes256-cbc | hmac-sha1 | RSA 2048 | 2015-09-22 | 2017-09-22 | Yes | Fails on the main service. Values shown are for the separate service. |
| C-18 | Kingston Pike Anesthesia Billing | OpenSSH\_for\_Windows\_8.1 | curve25519-sha256 | ecdsa-sha2-nistp256 | aes128-ctr | hmac-sha2-256-etm@openssh.com | Ed25519 | 2023-05-02 | 2025-05-02 | Yes | Connects, but sign-in fails: no password. |
| C-19 | Alcoa Highway Imaging Associates | JSCH-0.2.17 | curve25519-sha256 | ssh-ed25519 | aes128-ctr | hmac-sha2-256-etm@openssh.com | RSA 3072 | 2025-03-06 | 2027-03-06 | No | Works. |
| C-20 | Cedar Bluff Property Management | (FTPS) WS\_FTP 7.5 | n/a | n/a | n/a | n/a | None | n/a | n/a | n/a | Fails: FTPS is off. |
| C-21 | Ridgeline Auto Finance | WinSCP\_release\_5.21.8 | n/a | n/a | n/a | n/a | RSA 2048 | 2022-03-09 | 2024-03-09 | Yes | Not applicable. Login is removed. |
| C-22 | Loudon Ridge HOA Services | WinSCP\_release\_6.5 | curve25519-sha256 | ssh-ed25519 | aes256-ctr | hmac-sha2-256 | None | n/a | n/a | n/a | Connects, but sign-in fails: no key. |
| V-01 | Postal Address Direct | (FTPS) vendor server | n/a | n/a | n/a | n/a | None | n/a | n/a | n/a | Fails: FTPS is not allowed. Their SFTP server is not in the debug logs, so check it. |
| V-02 | ClearPane eStatements | OpenSSH\_8.4 | curve25519-sha256 | ssh-ed25519 | aes256-gcm@openssh.com | (built in) | RSA 4096 | 2021-06-15 | 2023-06-15 | Yes | Works. Moves from ChaCha20 to AES with our new outbound settings. |
| V-03 | Piedmont Print Recovery | OpenSSH\_6.6.1p1 | curve25519-sha256@libssh.org | ssh-ed25519 | aes256-gcm@openssh.com | (built in) | RSA 2048 | 2018-03-21 | 2020-03-21 | Yes | Connects, but sign-in fails: RSA with SHA-1. Needs a new key. |
| W-01 | Upload portal | nginx 1.18.0 | n/a | n/a | n/a | n/a | None | n/a | n/a | n/a | Works. TLS 1.2 and 1.3 only. |

## STD-06\_Secure\_File\_Transfer\_Standard\_v1.0.docx

[Open the file](output/STD-06_Secure_File_Transfer_Standard_v1.0.docx) · Word document, 55 KB

| **Document number** | STD-06                                                               |
|---------------------|----------------------------------------------------------------------|
| **Version**         | 1.0                                                                  |
| **Status**          | For approval, Security Committee meeting of March 5, 2026            |
| **Effective date**  | April 1, 2026. Switch-over night: Wednesday, June 24, 2026 (see 4.9) |
| **Owner**           | Hassan Okafor, Information Security Engineer                         |
| **Approved by**     | Security Committee, vote due March 5, 2026                           |
| **Next review due** | March 2027                                                           |
| **Replaces**        | GL-07 FTP Guidelines (October 2017)                                  |

#### 1. Purpose

This standard sets the rules for exchanging files with clients and vendors over the internet. It supports sections 4, 6 and 7 of the Information Security Policy (ISP-01) and replaces GL-07.

#### 2. Scope

It applies to every file transfer between Fort Loudoun Statement Services (FLSS) and a partner, in or out, whatever the class of the information. It covers the SFTP server (sftp01), the jobs that send files to vendors, and the browser upload portal. There is one set of rules for every partner.

Passwords on these accounts also follow STD-02. Removable media follow STD-04. From April 1, 2026, any mention of GL-07 in another FLSS document means this standard.

#### 3. Roles

| **Role**                       | **Responsibility**                                                                                                                                                     |
|--------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Security Committee             | Approves this standard and any exception to it.                                                                                                                        |
| Information Security Engineer  | Owns this standard, chooses the allowed algorithms, runs the account review, keeps the exceptions register.                                                            |
| Systems Administrator          | Runs sftp01, the outbound jobs and the upload portal to this standard. Keeps the connection list. Loads, replaces and removes keys. Owns the keys that belong to FLSS. |
| Compliance and Quality Manager | Checks each client contract for transfer terms and tells the Information Security Engineer when one is stricter than this standard.                                    |
| Data Processing Lead           | Confirms test files. Moves what a job needs to the job archive before the transfer copy is deleted.                                                                    |
| Client Services Manager        | Sends clients notice of changes. Collects client contacts, keys and requests to remove a login.                                                                        |

#### 4. Requirements

"Shall" marks a requirement. "Should" marks a recommendation. 4.9 says when each requirement starts.

##### 4.1 Connections

**4.1.1** Files shall be exchanged with partners only by SFTP or through the upload portal. FTP and FTPS shall not be used.

**4.1.2** The same requirements shall apply to every partner. Where a client contract is stricter, the contract applies to that client (ISP-01, 4.3).

**4.1.3** Every connection shall be on the connection list with its partner, direction, login, data and class, purpose, FLSS owner, partner contact, network address, and the type, length and install date of its key.

**4.1.4** Before a connection is opened, the client’s contract shall be checked for transfer terms and a test file shall be sent and confirmed.

**4.1.5** A planned change that affects how a partner connects shall wait until every contract notice period it triggers has run out. It shall then be made in a regular change window (ISP-01, section 8).

##### 4.2 Encryption in transit

**4.2.1** sftp01, the outbound jobs and the upload portal shall use only the algorithms and key lengths in Table 1. They shall be set by name and not left to product defaults.

**Table 1. What is allowed**

[TABLE]

**4.2.2** Nothing outside Table 1 shall be switched on. That rules out SHA-1 in any role, CBC ciphers, 3DES, MD5, DSA keys, and TLS 1.0 and 1.1. ChaCha20-Poly1305 is left out because two client contracts call for AES.

**4.2.3** An old algorithm shall never be turned on for the main service to suit one partner. Where the Security Committee has approved an exception, it shall run as a separate service that only the named partner can reach.

**4.2.4** Where a contract calls for it, files shall also be encrypted with OpenPGP before they are sent. This is in addition to the encrypted connection, not in place of it. Connections that use OpenPGP today shall keep using it.

##### 4.3 Sign-in

**4.3.1** Every SFTP sign-in, in or out, shall use a key pair. A password alone shall not be accepted.

**4.3.2** Each partner login shall be locked to the partner’s own fixed internet address, unless the partner has none and 4.3.3 applies.

**4.3.3** A partner with no fixed address shall sign in with a key and a password together. The password shall meet STD-02, 4.1.2.

**4.3.4** Upload portal users shall sign in with a password and an authenticator app.

**4.3.5** Each connection shall have its own login, limited to file transfer inside that partner’s own folder.

**4.3.6** Outbound jobs shall check the vendor’s host key against a fingerprint confirmed with the vendor by phone, and shall stop if it does not match.

**4.3.7** Only the public half of a key shall be sent between FLSS and a partner. Its fingerprint shall be confirmed by phone, on a number already on file, before the key is loaded. Passwords shall be given by phone and never in the same message as the login name.

##### 4.4 Keys

**4.4.1** Every new key shall meet Table 1.

**4.4.2** An RSA 2048 key already in use on April 1, 2026 may stay until it is next due for replacement. A shorter key shall be removed by switch-over night.

**4.4.3** Every sign-in key and every OpenPGP key belonging to FLSS shall be replaced at least every 24 months, counted from the day it was installed or made. It shall be replaced at once if compromise is known or suspected. Keys already past 24 months on April 1, 2026 follow 4.9.

**4.4.4** Every key shall have a named owner: the Systems Administrator for FLSS keys, the named contact for a partner’s key.

**4.4.5** FLSS private keys shall be readable only by the account that uses them. A different key shall be used for each vendor.

**4.4.6** The RSA host key on sftp01 shall be replaced on switch-over night. After that, all sftp01 host keys shall be replaced at least every 24 months, counted from that night, with notice to every client.

##### 4.5 Account life cycle

**4.5.1** A partner’s login and keys shall be disabled within 24 hours of the partner’s request, or of the end of the contract or need.

**4.5.2** The Information Security Engineer shall review every account that can reach the transfer systems, staff accounts included, at least every six months and keep a record of each review.

**4.5.3** A login with a yearly or seasonal use shall be kept disabled between uses. Any other login not used for 90 days shall be disabled (STD-02, 4.4.2).

##### 4.6 Storage and deletion

**4.6.1** Partner files shall be held only on encrypted storage. This includes files waiting to go out.

**4.6.2** An inbound file shall stay on the transfer server for 10 calendar days after it arrives. The next nightly clean-up shall then delete it, so that no file is older than 11 days.

**4.6.3** An outbound copy shall be deleted once the vendor has confirmed it, and in any case within the same limit.

**4.6.4** The clean-up shall cover every place partner files are held for transfer: sftp01, the outbound jobs and the upload portal.

##### 4.7 Logs

**4.7.1** The transfer systems shall record sign-ins, failed sign-ins and administrator actions. For each file sent, fetched, renamed or deleted they shall record the login or partner, the file name and the time. For inbound connections they shall also record the source address.

**4.7.2** Logs shall be copied to log01 every night and kept for at least 18 months.

##### 4.8 Problems

**4.8.1** Anyone who suspects that a file, login or key has been lost, exposed or misused shall tell the Information Security Engineer at once. PLN-01 then applies and holds the client notification times.

**4.8.2** The Systems Administrator shall suspend a connection at once when the Information Security Engineer asks.

##### 4.9 When the requirements start

**4.9.1** The requirements shall apply from the dates in Table 2.

**Table 2. Start dates**

| **From or by**                                                      | **What applies**                                                                                                                                                                                                                                                       |
|---------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| From April 1, 2026                                                  | Every requirement except those listed below. Any new connection and any new key meets this standard in full from this date.                                                                                                                                            |
| By switch-over night, Wednesday, June 24, 2026, 7:00 pm to 11:00 pm | For connections that existed on April 1: 4.1.1, 4.2, 4.3.1, 4.3.3 and 4.3.6. Also the removal of keys shorter than RSA 2048 (4.4.2) and the new RSA host key (4.4.6). A partner that has to change something for this night replaces its sign-in key at the same time. |
| By December 31, 2026                                                | Replacement of every other sign-in key that was more than 24 months old on April 1, 2026.                                                                                                                                                                              |
| Exceptions in Appendix B                                            | Emory Gap Water to August 31, 2026. Cherokee Bluff Medical to September 30, 2026.                                                                                                                                                                                      |

**4.9.2** Between April 1 and switch-over night, connections that already exist may carry on as they are, including those that still sign in with a password alone.

**4.9.3** A partner that is not ready on switch-over night shall be suspended, or moved to the upload portal, until it meets this standard. The old settings shall not be turned back on for it.

#### 5. Exceptions

Exceptions follow section 10 of ISP-01. Requests go to the Information Security Engineer on form F-11. Two exceptions come to the Committee with this standard, for approval in the same vote: Emory Gap Water and Cherokee Bluff Medical. Appendix B sets out the details ISP-01 asks for and the settings that keep both apart from everyone else.

#### 6. How compliance is checked

| **Requirement**       | **Check**                                                                                                               | **Who**                        | **How often**                  |
|-----------------------|-------------------------------------------------------------------------------------------------------------------------|--------------------------------|--------------------------------|
| 4.1.1                 | Scan of FLSS public addresses. The transfer systems answer only on ports 22 and 443                                     | Information Security Engineer  | Quarterly                      |
| 4.1.3, 4.3.5, 4.5.3   | Connection list compared with the logins on sftp01, the outbound jobs and the portal, with last sign-in dates           | Information Security Engineer  | Quarterly                      |
| 4.1.2, 4.1.4, 4.1.5   | Contract check, test result and notice dates on each change record                                                      | Compliance and Quality Manager | Each new or changed connection |
| 4.2.1, 4.2.2          | Live settings exported (A.9) and compared with Table 1. TLS scan of the portal                                          | Information Security Engineer  | Monthly                        |
| 4.2.3                 | Separate service compared with Appendix B, until it is closed                                                           | Information Security Engineer  | Monthly                        |
| 4.2.4                 | One recent file from each contract that calls for OpenPGP                                                               | Information Security Engineer  | Every six months               |
| 4.3.1, 4.3.3, 4.3.4   | Sign-in logs filtered for sign-ins with a password alone. Expected result: none                                         | Information Security Engineer  | Monthly                        |
| 4.3.2                 | Source addresses in the log compared with the connection list                                                           | Information Security Engineer  | Monthly                        |
| 4.3.6                 | Outbound settings compared with A.6. Vendor fingerprints have a dated phone confirmation                                | Information Security Engineer  | Every six months               |
| 4.3.7, 4.4.1 to 4.4.6 | Key listing (A.3) and OpenPGP and host keys: type, length, date, owner, phone confirmation                              | Information Security Engineer  | Quarterly                      |
| 4.5.1                 | Time of each removal request compared with the time the login was disabled                                              | Information Security Engineer  | Quarterly                      |
| 4.5.2                 | Signed account review                                                                                                   | Information Security Engineer  | April and October              |
| 4.6.1                 | Storage locations compared with the list of encrypted disks                                                             | Systems Administrator          | Every six months               |
| 4.6.2 to 4.6.4        | Search for partner files older than 11 days. Expected result: none                                                      | Systems Administrator          | Monthly                        |
| 4.7.1, 4.7.2          | One test file followed from sftp01 to log01. Date of the oldest transfer log held                                       | Information Security Engineer  | Quarterly                      |
| 4.8.1, 4.8.2          | Incident records under PLN-01                                                                                           | Information Security Engineer  | Each incident                  |
| 4.9                   | Switch-over result reported to the Committee July 2, 2026. Keys still past 24 months reported each month to December 31 | Information Security Engineer  | As stated                      |

#### 7. Definitions

| **Term**          | **Meaning**                                                                                                     |
|-------------------|-----------------------------------------------------------------------------------------------------------------|
| Algorithm         | The published method a program uses to encrypt, to check for changes, or to prove identity.                     |
| Fingerprint       | A short code worked out from a key. Two people can read it to each other to confirm they hold the same key.     |
| FTPS              | An older way to transfer files, using FTP inside a TLS connection. Not allowed under this standard.             |
| Host key          | The key a server uses to prove that it is the right server.                                                     |
| Inbound, outbound | Inbound: the partner sends files to FLSS. Outbound: FLSS signs in to the vendor’s server and sends files there. |
| Key pair          | A private key held by one party and a matching public key registered with the other.                            |
| OpenPGP           | A way to encrypt the file itself, so that it stays encrypted after it arrives.                                  |
| Partner           | A client or vendor that exchanges files with FLSS.                                                              |
| SFTP              | File transfer inside an SSH connection, on port 22.                                                             |
| Sign-in key       | The key pair a partner, or an FLSS job, uses to sign in.                                                        |
| Switch-over night | June 24, 2026, when the old algorithms and FTPS are turned off and the RSA host key is replaced.                |
| Upload portal     | The FLSS web page where small clients upload files through a browser.                                           |

#### 8. Related documents

- ISP-01 Information Security Policy, version 3.2

- STD-02 Authentication and Password Standard, version 2.1

- GL-07 FTP Guidelines (2017), replaced by this standard

- PLN-01 Incident Response Plan

- F-11 Exception request form

- STD-06 Connection Schedule (Excel), one row for each connection

- NIST SP 800-52 Rev. 2, Guidelines for TLS Implementations

- NIST SP 800-57 Part 1 Rev. 5, Recommendation for Key Management

- NIST SP 800-131A Rev. 2, Transitioning the Use of Cryptographic Algorithms and Key Lengths

- RFC 9142, Key Exchange Method Updates and Recommendations for SSH

#### 9. Revision history

| **Version** | **Date**    | **Author** | **Change**                                                                                                                          |
|-------------|-------------|------------|-------------------------------------------------------------------------------------------------------------------------------------|
| 1.0         | Mar 5, 2026 | H. Okafor  | First issue, for approval. Replaces GL-07. FTPS withdrawn, allowed algorithms named, keys required, 10-day deletion, 18-month logs. |

#### Appendix A. Server settings

For the Systems Administrator. The settings are for sftp01 as it is now: Ubuntu 22.04 with OpenSSH 8.9. Long lines wrap on this page but are one line in the file. Words in CAPITALS are for you to fill in. If a setting here and Table 1 ever disagree, Table 1 is the rule.

##### A.1 Order of work

| **When**                              | **What**                                                                                                                                                                                                                                       | **Where**     |
|---------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------|
| Wed, March 11 window                  | Nightly clean-up at 10 days. File logging on. Log01 keeps 18 months.                                                                                                                                                                           | A.8           |
| By Fri, March 13                      | Make the new RSA host key but do not use it yet. Give its fingerprint to the Client Services Manager for the March 16 letters.                                                                                                                 | A.2           |
| March 16 to June 17                   | Load each partner’s new key next to the old one and have them send a test file. sftp01 already accepts everything in Table 1, so they can test at any time. Set up Cedar Bluff on SFTP. Exchange keys with Postal Address Direct and Piedmont. | A.3, A.5, A.6 |
| Wed, May 13 window                    | Start the separate service for Emory Gap and Cherokee Bluff, so that both have used it for real before June 24.                                                                                                                                | B.2           |
| Wed, June 17                          | Tell the Information Security Engineer which partners on the connection schedule have not yet sent a test file.                                                                                                                                | Schedule      |
| **Wed, June 24, 7:00 pm to 11:00 pm** | **Switch-over.**                                                                                                                                                                                                                               | A.9           |
| Wed, August 26 window                 | Move Emory Gap to the main service.                                                                                                                                                                                                            | B.3           |
| Wed, September 23 window              | Move Cherokee Bluff to the main service. Close the separate service.                                                                                                                                                                           | B.3           |
| Wed, December 23 window               | Last window to replace remaining old keys (due December 31) and the FLSS OpenPGP key (expires January 13, 2027). Tellico Shores and Sweet Creek need 60 days’ notice of the OpenPGP change, so their letters go by October 23.                 | A.3           |

##### A.2 Host keys

Make the new RSA key and read out its fingerprint. Nothing changes for partners until it is moved into place on June 24.

ssh-keygen -t rsa -b 4096 -N "" -C "root@sftp01 2026" -f /etc/ssh/ssh_host_rsa_key.new

ssh-keygen -lf /etc/ssh/ssh_host_rsa_key.new.pub

The Ed25519 and ECDSA host keys stay as they are. The old RSA key is kept only for the separate service (B.2).

##### A.3 Partner keys and passwords

One line for each key in the login’s authorized_keys file, starting with the partner’s fixed address and ending with the connection number, owner and install date:

from="PARTNER-ADDRESS" ssh-ed25519 AAAA...KEY... C-06 OWNER-NAME 2026-05-04

- Add from= to the existing keys too, by June 24. The firewall sees addresses, not logins. Port 22 has to stay open to any address for the three partners without a fixed one, so the server has to hold everyone else to their own address. First check that the log on sftp01 shows the partner’s address and not the firewall’s.

- Leave from= off for bcgud, kpanes and lrhoa. Give each a new random password with openssl rand -base64 18 (24 characters). Check that the lockout in STD-02, 4.1.4 covers these three.

- For every other partner login, clear the password once the key works: usermod -p '\*' LOGIN

- OpenSSH 8.9 cannot refuse a short RSA key by itself. List every key and look at the first number (the length). Remove any RSA key under 2048.

getent passwd \| while IFS=: read -r u \_ \_ \_ \_ h \_; do

f="\$h/.ssh/authorized_keys"

\[ -f "\$f" \] && ssh-keygen -lf "\$f" \| sed "s/^/\$u /"

done

##### A.4 Main service: /etc/ssh/sshd_config from June 24

This replaces the whole file. The four lines that began with a plus sign in 2022 are gone. Passwords are off for everyone except the three named logins, administrators included, so make sure your own key works before you reload. STD-02, 4.2.1 still applies to administrator sign-in.

\# /etc/ssh/sshd_config for sftp01, STD-06 version 1.0, from June 24, 2026

Port 22

ListenAddress 10.20.5.15

HostKey /etc/ssh/ssh_host_rsa_key

HostKey /etc/ssh/ssh_host_ecdsa_key

HostKey /etc/ssh/ssh_host_ed25519_key

\# STD-06 Table 1. No plus signs: these lists replace the defaults.

KexAlgorithms sntrup761x25519-sha512@openssh.com,curve25519-sha256,curve25519-sha256@libssh.org,ecdh-sha2-nistp256,ecdh-sha2-nistp384,ecdh-sha2-nistp521,diffie-hellman-group16-sha512,diffie-hellman-group18-sha512,diffie-hellman-group-exchange-sha256,diffie-hellman-group14-sha256

HostKeyAlgorithms ssh-ed25519,ecdsa-sha2-nistp256,rsa-sha2-512,rsa-sha2-256

PubkeyAcceptedAlgorithms ssh-ed25519,ecdsa-sha2-nistp256,ecdsa-sha2-nistp384,rsa-sha2-512,rsa-sha2-256

Ciphers aes256-gcm@openssh.com,aes128-gcm@openssh.com,aes256-ctr,aes128-ctr

MACs hmac-sha2-256-etm@openssh.com,hmac-sha2-512-etm@openssh.com,hmac-sha2-256,hmac-sha2-512

SyslogFacility AUTH

LogLevel VERBOSE

LoginGraceTime 120

MaxAuthTries 6

PermitRootLogin no

PubkeyAuthentication yes

PasswordAuthentication no

KbdInteractiveAuthentication no

AuthenticationMethods publickey

UsePAM yes

X11Forwarding no

ClientAliveInterval 300

ClientAliveCountMax 3

AllowGroups sftp-partners it-admins

Subsystem sftp internal-sftp -f AUTH -l INFO

\# No fixed address: key and password together (STD-06 4.3.3).

\# Keep this block above the next one. The first match wins.

Match User bcgud,kpanes,lrhoa

PasswordAuthentication yes

AuthenticationMethods publickey,password

Match Group sftp-partners

ChrootDirectory /srv/sftp/%u

ForceCommand internal-sftp -f AUTH -l INFO

DisableForwarding yes

PermitTTY no

##### A.5 Cedar Bluff and the end of FTPS

Before June 24, add cbpm to the sftp-partners group, make its folder under /srv/sftp like the others, load its key and open port 22 to its address. On June 24:

systemctl disable --now vsftpd

Remove the package (apt purge vsftpd) a week later, once nobody needs the old settings to go back to.

- Close port 990 and any FTPS data ports at the firewall, inbound and, once Postal Address Direct has moved, outbound.

- vsftpd.conf sets no local_root, so Cedar Bluff’s uploads go to its home folder. If that is not under /srv/sftp, those files are off the encrypted disk and the nightly clean-up has never reached them. Check, and clear them out in the March 11 window.

##### A.6 Outbound jobs: /etc/ssh/ssh_config.d/partners.conf from June 24

Make one new key for Piedmont and one for Postal Address Direct. Send each vendor the .pub file only. ClearPane’s key is replaced the same way by December 31; change its IdentityFile line then.

sudo -u jobs ssh-keygen -t ed25519 -C "flss-piedmont 2026" -f /home/jobs/.ssh/piedmont_ed25519

sudo -u jobs ssh-keygen -t ed25519 -C "flss-postaladdress 2026" -f /home/jobs/.ssh/postaladdress_ed25519

These jobs run unattended, so the keys have no passphrase. Keep /home/jobs/.ssh at mode 700 and the keys at 600.

\# /etc/ssh/ssh_config.d/partners.conf, STD-06 version 1.0, from June 24, 2026

Host clearpane

HostName sftp.clearpane.example

User flss_prod

IdentityFile /home/jobs/.ssh/clearpane_rsa

Host piedmont

HostName sftp.piedmontprint.example

User ftloudoun

IdentityFile /home/jobs/.ssh/piedmont_ed25519

Host postaladdress

HostName SFTP-ADDRESS-FROM-VENDOR

User LOGIN-FROM-VENDOR

IdentityFile /home/jobs/.ssh/postaladdress_ed25519

Host clearpane piedmont postaladdress

KexAlgorithms sntrup761x25519-sha512@openssh.com,curve25519-sha256,curve25519-sha256@libssh.org,ecdh-sha2-nistp256,ecdh-sha2-nistp384,ecdh-sha2-nistp521,diffie-hellman-group16-sha512,diffie-hellman-group18-sha512,diffie-hellman-group-exchange-sha256,diffie-hellman-group14-sha256

HostKeyAlgorithms ssh-ed25519,ecdsa-sha2-nistp256,rsa-sha2-512,rsa-sha2-256

PubkeyAcceptedAlgorithms ssh-ed25519,ecdsa-sha2-nistp256,ecdsa-sha2-nistp384,rsa-sha2-512,rsa-sha2-256

Ciphers aes256-gcm@openssh.com,aes128-gcm@openssh.com,aes256-ctr,aes128-ctr

MACs hmac-sha2-256-etm@openssh.com,hmac-sha2-512-etm@openssh.com,hmac-sha2-256,hmac-sha2-512

IdentitiesOnly yes

PasswordAuthentication no

BatchMode yes

StrictHostKeyChecking yes

UpdateHostKeys no

UserKnownHostsFile /home/jobs/.ssh/known_hosts

GlobalKnownHostsFile /dev/null

- Piedmont’s server was never checked (StrictHostKeyChecking no). Remove its saved key with ssh-keygen -R, confirm the fingerprint with Piedmont by phone and save it again. Do the same for Postal Address Direct.

- Postal Address Direct’s SFTP server is not in the debug logs. Check early that it offers something from each row of Table 1. After June 24, remove the lftp job and its saved password.

- Files waiting to go out have to sit on the encrypted disk. Move any staging folder under /home/jobs to /srv/sftp, where the clean-up also reaches it.

##### A.7 Upload portal

TLS 1.2 and 1.3 only, as now. Compare the nginx settings with these and correct any difference by June 24:

ssl_protocols TLSv1.2 TLSv1.3;

ssl_ciphers ECDHE-ECDSA-AES256-GCM-SHA384:ECDHE-RSA-AES256-GCM-SHA384:ECDHE-ECDSA-AES128-GCM-SHA256:ECDHE-RSA-AES128-GCM-SHA256;

ssl_ecdh_curve X25519:prime256v1:secp384r1;

nginx 1.18 cannot set the TLS 1.3 list itself. Add this line under \[system_default_sect\] in /etc/ssl/openssl.cnf on the portal server and restart nginx:

Ciphersuites = TLS_AES_256_GCM_SHA384:TLS_AES_128_GCM_SHA256

Check also that the portal deletes uploads on the 10-day rule, stores them on an encrypted disk, and logs the user, file name, time and source address to log01.

##### A.8 Clean-up and logs (March 11 window)

**Clean-up.** Replace the 2:15 am line in root’s crontab. -ctime counts from when the file arrived. -mtime would use the date the partner’s program put on the file, which can be weeks older, and would delete it too soon. The first run clears up to 90 days of files, so have the Data Processing Lead agree first.

15 2 \* \* \* find /srv/sftp -type f -ctime +9 -delete

**File logging.** In the sshd_config in use today, change the ForceCommand line in the Match Group sftp-partners block to the line below. The partner’s session cannot see the normal log, so each folder also needs its own log socket. Run the loop again whenever a partner is added.

ForceCommand internal-sftp -f AUTH -l INFO

for d in /srv/sftp/\*/; do u=\$(basename "\$d")

install -d -o root -g root -m 755 "/srv/sftp/\$u/dev"

echo "input(type=\\imuxsock\\ Socket=\\/srv/sftp/\$u/dev/log\\ CreatePath=\\on\\)"

done \> /etc/rsyslog.d/10-sftp-chroot.conf

systemctl restart rsyslog && sshd -t && systemctl reload ssh

Test with one login: send, fetch, rename and delete a file. Each should appear in auth.log with its name.

**Outbound logging.** In each job script:

set -o pipefail

sftp -b JOB.batch piedmont 2\>&1 \| logger -t sftp-out-piedmont -p auth.info

**log01.** Keep everything received from sftp01 and the portal for 550 days. After June 24, take the old FTPS log off the 11:40 pm line:

40 23 \* \* \* /usr/local/sbin/pushlogs.sh auth.log log01

##### A.9 Switch-over night

**1** Confirm the separate service is up and both its partners have used it (B.2).

**2** Save copies of /etc/ssh, partners.conf, the crontab and vsftpd.conf. Keep one administrator session open until the end.

**3** Move the new RSA host key into place. The old one is already saved under /etc/ssh/legacy.

mv /etc/ssh/ssh_host_rsa_key.new /etc/ssh/ssh_host_rsa_key

mv /etc/ssh/ssh_host_rsa_key.new.pub /etc/ssh/ssh_host_rsa_key.pub

**4** Install the new sshd_config (A.4). Run sshd -t. If it prints nothing, run systemctl reload ssh.

**5** Turn off FTPS (A.5). Install the new partners.conf (A.6).

**6** Remove every old partner key that has a replacement. Set the three new passwords, already given to the partners by phone.

**7** Run the checks below and send the output to the Information Security Engineer.

| **Check**                                                                                                              | **Expected result**                     |
|------------------------------------------------------------------------------------------------------------------------|-----------------------------------------|
| sshd -T \| grep -E '^(kex\|ciphers\|macs\|hostkeyalg\|pubkeyaccepted)' \| grep -E 'sha1\|cbc\|chacha20\|umac\|ssh-rsa' | Prints nothing                          |
| sshd -T -C user=bcgud,host=x,addr=198.51.100.7 \| grep authenticationmethods (repeat for kpanes, lrhoa)                | publickey,password                      |
| The same for any other partner login                                                                                   | publickey                               |
| From outside: ssh -o KexAlgorithms=diffie-hellman-group14-sha1 sftp.flssmail.com                                       | “no matching key exchange method found” |
| From outside: port 990 and port 2222                                                                                   | No answer                               |
| Key listing from A.3                                                                                                   | No RSA key under 2048                   |
| A test transfer to each of the three vendors                                                                           | Arrives, and is in the log              |
| Next morning: each daily partner’s files                                                                               | Arrived                                 |

**If it goes wrong.** If nobody can connect and it cannot be fixed by 10:30 pm, put the saved copies back and call the Information Security Engineer. If only one partner cannot connect, leave the new settings in place and use 4.9.3.

#### Appendix B. Exceptions for Emory Gap Water and Cherokee Bluff Medical

##### B.1 For the Committee and the exceptions register

[TABLE]

##### B.2 Setting up the separate service (May 13 window)

OpenSSH cannot allow an algorithm for one login only, so the two partners get their own copy of the service on port 2222. The firewall sends them there by their address. They keep dialing sftp.flssmail.com on port 22, see the same RSA host key as today, and have nothing to change. The service also accepts everything in Table 1, so their new software can be tested on it before go-live.

**1. Keep the old RSA host key for this service only.**

install -d -m 700 /etc/ssh/legacy

cp -p /etc/ssh/ssh_host_rsa_key /etc/ssh/legacy/ssh_host_rsa_key_2017

**2. Create /etc/ssh/sshd_config_legacy.** The old items are the last one on each of five lines. aes256-cbc is for Cherokee Bluff alone.

\# /etc/ssh/sshd_config_legacy for sftp01

\# STD-06 Appendix B exceptions: Emory Gap Water and Cherokee Bluff Medical only.

Port 2222

ListenAddress 10.20.5.15

PidFile /run/sshd-legacy.pid

HostKey /etc/ssh/legacy/ssh_host_rsa_key_2017

HostKey /etc/ssh/ssh_host_ecdsa_key

HostKey /etc/ssh/ssh_host_ed25519_key

\# STD-06 Table 1, plus the old item each of the two still needs (last on each line).

KexAlgorithms sntrup761x25519-sha512@openssh.com,curve25519-sha256,curve25519-sha256@libssh.org,ecdh-sha2-nistp256,ecdh-sha2-nistp384,ecdh-sha2-nistp521,diffie-hellman-group16-sha512,diffie-hellman-group18-sha512,diffie-hellman-group-exchange-sha256,diffie-hellman-group14-sha256,diffie-hellman-group14-sha1

HostKeyAlgorithms ssh-ed25519,ecdsa-sha2-nistp256,ssh-rsa

PubkeyAcceptedAlgorithms ssh-ed25519,ecdsa-sha2-nistp256,ecdsa-sha2-nistp384,rsa-sha2-512,rsa-sha2-256,ssh-rsa

Ciphers aes256-gcm@openssh.com,aes128-gcm@openssh.com,aes256-ctr,aes128-ctr,aes256-cbc

MACs hmac-sha2-256-etm@openssh.com,hmac-sha2-512-etm@openssh.com,hmac-sha2-256,hmac-sha2-512,hmac-sha1

\# Only these two logins, each only from its own address. Put in the real addresses.

AllowUsers egwu@EMORY-GAP-ADDRESS cbmg@CHEROKEE-BLUFF-ADDRESS

SyslogFacility AUTH

LogLevel VERBOSE

PermitRootLogin no

PubkeyAuthentication yes

PasswordAuthentication no

KbdInteractiveAuthentication no

AuthenticationMethods publickey

UsePAM yes

X11Forwarding no

ClientAliveInterval 300

ClientAliveCountMax 3

DisableForwarding yes

PermitTTY no

Subsystem sftp internal-sftp -f AUTH -l INFO

ChrootDirectory /srv/sftp/%u

ForceCommand internal-sftp -f AUTH -l INFO

**3. Create /etc/systemd/system/ssh-legacy.service.** RuntimeDirectoryPreserve matters: without it, stopping this service would also break the main one.

\# /etc/systemd/system/ssh-legacy.service

\[Unit\]

Description=Separate SFTP service for STD-06 Appendix B exceptions

After=network.target

\[Service\]

ExecStartPre=/usr/sbin/sshd -t -f /etc/ssh/sshd_config_legacy

ExecStart=/usr/sbin/sshd -D -f /etc/ssh/sshd_config_legacy

KillMode=process

Restart=on-failure

RuntimeDirectory=sshd

RuntimeDirectoryMode=0755

RuntimeDirectoryPreserve=yes

\[Install\]

WantedBy=multi-user.target

systemctl daemon-reload && systemctl enable --now ssh-legacy

**4. Redirect the two partners at the firewall.**

| **From**                       | **To (public side)**       | **Send to**           |
|--------------------------------|----------------------------|-----------------------|
| Emory Gap’s fixed address      | sftp.flssmail.com, port 22 | 10.20.5.15, port 2222 |
| Cherokee Bluff’s fixed address | sftp.flssmail.com, port 22 | 10.20.5.15, port 2222 |
| Any other address              | Port 2222                  | Block                 |

If the firewall cannot choose the port by source address, do it on sftp01 instead. Save this as its own file, load it with nft -f, and have it load at start-up:

table ip std06_legacy {

chain prerouting {

type nat hook prerouting priority dstnat; policy accept;

ip saddr { EMORY-GAP-ADDRESS, CHEROKEE-BLUFF-ADDRESS } ip daddr 10.20.5.15 tcp dport 22 redirect to :2222

}

}

**5. Check.** Cherokee Bluff sends weekly and Emory Gap near the end of the month, so both should have come through by early June. grep "port 2222" /var/log/auth.log shows each connection and its address. Trying any other login on port 2222 should fail.

##### B.3 Closing it

**1 Emory Gap, week of August 17.** Get a new key from them (Table 1) and load it. Have the new release send a test file. Confirm from a debug log that it used only Table 1 algorithms.

**2 Wednesday, August 26 window.** Remove their redirect, take egwu off the AllowUsers line, delete their old key, and have them send another test. Their month-end file follows within days, and the next open window is September 23, after the exception has ended.

**3 Cherokee Bluff, week of September 14.** The same steps with cbmg. Remove the redirect in the **Wednesday, September 23 window**.

**4 The same night,** close the service for good and delete the old host key:

systemctl disable --now ssh-legacy

rm /etc/systemd/system/ssh-legacy.service /etc/ssh/sshd_config_legacy

shred -u /etc/ssh/legacy/ssh_host_rsa_key_2017 && rmdir /etc/ssh/legacy

systemctl daemon-reload

**5** Remove the port 2222 rules. Destroy any backup copy of the old host key. The Information Security Engineer reports the close to the Committee on October 1.

#### Appendix C. Contract terms this standard meets

ISP-01, 4.3 asks for standards that meet the strictest contract term wherever that is practical. These are the strictest terms in the contract list of February 9, 2026.


… (the rest is in the original file)
