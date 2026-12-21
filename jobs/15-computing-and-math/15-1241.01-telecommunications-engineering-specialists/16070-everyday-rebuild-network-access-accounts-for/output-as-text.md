# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Local\_Account\_Change\_List\_2026-014.xlsx

[Open the file](output/Local_Account_Change_List_2026-014.xlsx) · Excel workbook, 17 KB

**Sheet: Change list**

| Walnut Fork Regional Water District |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Local account changes, request 2026-014, window Tuesday, June 30, 2026, 18:00 to 22:00 |   |   |   |   |   |   |
| Work from top to bottom. \[Square brackets\] mark where Gloria Yang types a password from the sheet named in column F. Never paste or type the brackets. |   |   |   |   |   |   |
| Radio accounts: go by the username, not the slot. Slots are from the June 12 export. |   |   |   |   |   |   |
| Step | Device | Account | Action | IOS command or radio setting | Password from | Done |
| Before the first device   TACACS+ server wf-aaa1 |   |   |   |   |   |   |
| 0.1 | wf-aaa1 |   | Keep the old file | cp -p /etc/tac\_plus/tac\_plus.conf /etc/tac\_plus/tac\_plus.conf.old |   |   |
| 0.2 | wf-aaa1 |   | Copy in the new file, then check it | tac\_plus -P -C /etc/tac\_plus/tac\_plus.conf |   |   |
| 0.3 | wf-aaa1 |   | Load it at 18:00, only if 0.2 shows no error | systemctl reload tac\_plus |   |   |
| 0.4 | OPS-RTR-1 | c-lsantiago | Log in with the new password | Must work before going on. The field technician role cannot change local accounts; the new role can. Use this login on every router and switch below. | A-011 sheet, TACACS+ password |   |
| 1   OPS-RTR-1   10.61.10.1   Router, Cisco C8200L-1N-4T   Operations Center, Etna |   |   |   |   |   |   |
| 1.1 | OPS-RTR-1 | wfadmin | No change | Nothing to do. wfadmin is the only local account and envelope BG-10-05 stays in force. |   |   |
| 2   OPS-SW-1   10.61.10.11   Switch, Cisco C9300-24T   Operations Center, Etna |   |   |   |   |   |   |
| 2.1 | OPS-SW-1 | wfadmin | No change | Nothing to do. wfadmin is the only local account and envelope BG-10-05 stays in force. |   |   |
| 3   OPS-SW-2   10.61.10.12   Switch, Cisco C9300-24T   Operations Center, Etna |   |   |   |   |   |   |
| 3.1 | OPS-SW-2 | wfadmin | No change | Nothing to do. wfadmin is the only local account and envelope BG-10-05 stays in force. |   |   |
| 4   OPS-PTP-1   10.61.10.21   Radio, Cambium PTP 670   Operations Center, Etna   Link to TNK-1 |   |   |   |   |   |   |
| 4.1 | OPS-PTP-1 | wfadmin | Log in to the web interface | https://10.61.10.21  as wfadmin | BG-10-05 envelope (current) |   |
| 4.2 | OPS-PTP-1 | abegay | Delete account | Slot 5: delete abegay |   |   |
| 4.3 | OPS-PTP-1 | c-jarmstrong | New password | Slot 2: password \[A-001 radio\]. Role stays System Administrator | A-001 sheet, radio password |   |
| 4.4 | OPS-PTP-1 | c-lsantiago | New role and password | Slot 3: role Read Only to System Administrator; password \[A-011 radio\] | A-011 sheet, radio password |   |
| 4.5 | OPS-PTP-1 |   | Check | Accounts left: wfadmin, c-jarmstrong, c-lsantiago, gyang. wfadmin password unchanged |   |   |
| 5   WTP-RTR-1   10.61.20.1   Router, Cisco C8200L-1N-4T   Walnut Fork Water Treatment Plant |   |   |   |   |   |   |
| 5.1 | WTP-RTR-1 |   | Enter configuration | configure terminal |   |   |
| 5.2 | WTP-RTR-1 | wfadmin | New password | username wfadmin privilege 15 algorithm-type scrypt secret \[BG-20-05\] | BG-20-05 sheet |   |
| 5.3 | WTP-RTR-1 |   | Leave configuration | end |   |   |
| 5.4 | WTP-RTR-1 |   | Check: wfadmin only, secret 9 | show running-config \| include ^username |   |   |
| 5.5 | WTP-RTR-1 |   | Save | write memory |   |   |
| 6   WTP-SW-1   10.61.20.11   Switch, Cisco C9300-24T   Walnut Fork Water Treatment Plant |   |   |   |   |   |   |
| 6.1 | WTP-SW-1 |   | Enter configuration | configure terminal |   |   |
| 6.2 | WTP-SW-1 | corrigan | Remove | no username corrigan |   |   |
| 6.3 | WTP-SW-1 | corrigan | Confirm | Press Enter at the \[confirm\] prompt. Do not paste past the line above. |   |   |
| 6.4 | WTP-SW-1 | wfadmin | New password | username wfadmin privilege 15 algorithm-type scrypt secret \[BG-20-05\] | BG-20-05 sheet |   |
| 6.5 | WTP-SW-1 |   | Leave configuration | end |   |   |
| 6.6 | WTP-SW-1 |   | Check: wfadmin only, secret 9 | show running-config \| include ^username |   |   |
| 6.7 | WTP-SW-1 |   | Save | write memory |   |   |
| 7   WTP-SW-2   10.61.20.12   Switch, Cisco C9300-24T   Walnut Fork Water Treatment Plant |   |   |   |   |   |   |
| 7.1 | WTP-SW-2 |   | Enter configuration | configure terminal |   |   |
| 7.2 | WTP-SW-2 | corrigan | Remove | no username corrigan |   |   |
| 7.3 | WTP-SW-2 | corrigan | Confirm | Press Enter at the \[confirm\] prompt. Do not paste past the line above. |   |   |
| 7.4 | WTP-SW-2 | wfadmin | New password | username wfadmin privilege 15 algorithm-type scrypt secret \[BG-20-05\] | BG-20-05 sheet |   |
| 7.5 | WTP-SW-2 |   | Leave configuration | end |   |   |
| 7.6 | WTP-SW-2 |   | Check: wfadmin only, secret 9 | show running-config \| include ^username |   |   |
| 7.7 | WTP-SW-2 |   | Save | write memory |   |   |
| 8   BPS-1-RTR-1   10.61.31.1   Router, Cisco IR1101-K9   Refugee Road Booster Station |   |   |   |   |   |   |
| 8.1 | BPS-1-RTR-1 |   | Enter configuration | configure terminal |   |   |
| 8.2 | BPS-1-RTR-1 | fieldtech2 | Remove | no username fieldtech2 |   |   |
| 8.3 | BPS-1-RTR-1 | fieldtech2 | Confirm | Press Enter at the \[confirm\] prompt. Do not paste past the line above. |   |   |
| 8.4 | BPS-1-RTR-1 | wfadmin | New password | username wfadmin privilege 15 algorithm-type scrypt secret \[BG-31-05\] | BG-31-05 sheet |   |
| 8.5 | BPS-1-RTR-1 |   | Leave configuration | end |   |   |
| 8.6 | BPS-1-RTR-1 |   | Check: wfadmin only, secret 9 | show running-config \| include ^username |   |   |
| 8.7 | BPS-1-RTR-1 |   | Save | write memory |   |   |
| 9   BPS-1-SW-1   10.61.31.11   Switch, Cisco IE-3300-8T2S   Refugee Road Booster Station |   |   |   |   |   |   |
| 9.1 | BPS-1-SW-1 |   | Enter configuration | configure terminal |   |   |
| 9.2 | BPS-1-SW-1 | wfadmin | New password | username wfadmin privilege 15 algorithm-type scrypt secret \[BG-31-05\] | BG-31-05 sheet |   |
| 9.3 | BPS-1-SW-1 |   | Leave configuration | end |   |   |
| 9.4 | BPS-1-SW-1 |   | Check: wfadmin only, secret 9 | show running-config \| include ^username |   |   |
| 9.5 | BPS-1-SW-1 |   | Save | write memory |   |   |
| 10   BPS-1-PTP-1   10.61.31.21   Radio, Cambium PTP 670   Refugee Road Booster Station   Link to TNK-1 |   |   |   |   |   |   |
| 10.1 | BPS-1-PTP-1 | wfadmin | Log in to the web interface | https://10.61.31.21  as wfadmin | BG-31-04 envelope (current) |   |

… (162 more rows in the original file)

**Sheet: Envelopes**

| Walnut Fork Regional Water District |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Break-glass envelopes, request 2026-014, position on June 30, 2026 |   |   |   |   |   |   |   |   |   |
| Section 6.2: change if (a) a holder since the last change is leaving or moving to a role that may not take it, or (b) the password is more than 365 days old. |   |   |   |   |   |   |   |   |   |
| Site | Current envelope | Password set | Age on June 30, days | Out since then | Change? | Why | New envelope | Cabinet copy | Current envelope needed in the window? |
| OPS | BG-10-05 | 2025-11-18 | 224 | Justin Armstrong, 2026-02-03 | No | Neither (a) nor (b) | None | Leave | Yes, to log in to the radio. Reseal, same password (6.3). |
| WTP | BG-20-04 | 2025-08-05 | 329 | Benjamin Stephens, 2025-10-14 | Yes | (a) Benjamin Stephens is leaving | BG-20-05 | Swap | No. Superseded. |
| BPS-1 | BG-31-04 | 2025-08-06 | 328 | Douglas Carr, 2026-03-03 | Yes | (a) Douglas Carr is leaving | BG-31-05 | Swap | Yes, to log in to the radio. Superseded afterwards. |
| BPS-2 | BG-32-04 | 2026-01-22 | 159 | Leticia Santiago, 2026-02-12 | No | Neither (a) nor (b) | None | Leave | Yes, to log in to the radio. Reseal, same password (6.3). |
| BPS-3 | BG-33-03 | 2025-06-24 | 371 | Leticia Santiago, 2025-08-20 | Yes | (b) over 365 days | BG-33-04 | Swap | Yes, to log in to the radio. Superseded afterwards. |
| TNK-1 | BG-41-05 | 2025-08-06 | 328 | Leticia Santiago, 2025-08-21; Marvin Simmons, 2026-04-22 | Yes | (a) Marvin Simmons is leaving | BG-41-06 | Swap | Yes, to log in to the 3 radios. Superseded afterwards. |
| TNK-2 | BG-42-04 | 2025-09-16 | 287 | Douglas Carr, 2026-05-19 | Yes | (a) Douglas Carr is leaving | BG-42-05 | Swap | Yes, to log in to the 4 radios. Superseded afterwards. |
| TNK-3 | BG-43-03 | 2025-10-02 | 271 | Leticia Santiago, 2025-12-09 | No | Neither (a) nor (b) | None | Leave | Yes, to log in to the radio. Reseal, same password (6.3). |
| RWI | BG-50-03 | 2025-10-02 | 271 | Justin Armstrong, 2026-02-24 | No | Neither (a) nor (b) | None | Leave | No. Leave sealed. |

## tac\_plus.conf

[Open the file](output/tac_plus.conf) · CONF file, 6 KB

```
# /etc/tac_plus/tac_plus.conf        wf-aaa1 (10.61.10.5)
# Walnut Fork Regional Water District - OT network
# Maintained by Blacklick Microwave & Network Services for the District
# tac_plus F4.0.4.28
#
# 2024-01-16  JA   first build, roles per WF-OT-07
# 2024-07-01  JA   svc-corrigan added (request 2024-009)
# 2025-07-01  JA   annual renewals (request 2025-011)
# 2026-01-20  JA   gyang password (request 2026-002)
# 2026-02-03  JA   moved to new host, no account changes
# 2026-06-30  JA   closures, new accounts, renewals, role changes (request 2026-014)
#
# Check before loading:   tac_plus -P -C /etc/tac_plus/tac_plus.conf
# Load:                   systemctl reload tac_plus
#
# "login = des" is handed to the system crypt(), so $6$ (SHA-512) strings work here.
# No $enab15$ entry: exec lands on the role's privilege level, enable is not used.

accounting file = /var/log/tac_plus/tac_plus.acct

key = "nR7v-Tq2W_xE94mB.kd8"

# OPS core has its own key
host = 10.61.10.1 {
    key = "Hy3+pLw8.Zt6_Vc5QaMn"
}

# ---------------------------------------------------------------
# Site ACLs. Matched against the device's source address (the management
# address in the register). 10.61.<site code>.1 router, .11-.19 switches.
# Field technicians: whole site. Integrators: switches only.
# ---------------------------------------------------------------

# BPS-1, BPS-2, BPS-3, TNK-1, TNK-2, TNK-3
acl = begay_sites {
    permit = ^10\.61\.(31|32|33|41|42|43)\.
}

# WTP, BPS-1, BPS-2, BPS-3, TNK-1, TNK-2, TNK-3, RWI
acl = gilbert_switches {
    permit = ^10\.61\.(20|31|32|33|41|42|43|50)\.1[1-9]$
}

# BPS-1, BPS-2, BPS-3, RWI
acl = hanson_switches {
    permit = ^10\.61\.(31|32|33|50)\.1[1-9]$
}

# ---------------------------------------------------------------
# Groups (WF-OT-07 section 2)
# ---------------------------------------------------------------

group = netadmin {
    default service = permit
    service = exec {
        priv-lvl = 15
        idletime = 15
    }
}

group = fieldtech {
    service = exec {
        priv-lvl = 15
        idletime = 15
    }
    cmd = show { permit .* }
    cmd = ping { permit .* }
    cmd = traceroute { permit .* }
    cmd = clear { permit ^counters }
    cmd = configure { permit ^terminal }
    cmd = interface { permit .* }
    cmd = description { permit .* }
    cmd = shutdown { permit .* }
    cmd = no { permit ^shutdown permit ^description }
    cmd = write { permit ^memory }
    cmd = end { permit .* }
    cmd = exit { permit .* }
}

group = integrator {
    service = exec {
        priv-lvl = 15
        idletime = 10
    }
    cmd = show {
        deny ^running-config
        deny ^startup-config
        deny ^tech-support
        permit .*
    }
    cmd = ping { permit .* }
    cmd = configure { permit ^terminal }
    cmd = interface { permit "^GigabitEthernet *1/(0/)?([3-9]|1[0-9]|2[0-4])( |$)" }
    cmd = description { permit .* }
    cmd = switchport { permit "^access vlan (110|120|130)( |$)" }
    cmd = shutdown { permit .* }
    cmd = no { permit ^shutdown permit ^description }
    cmd = write { permit ^memory }
    cmd = end { permit .* }
    cmd = exit { permit .* }
}

group = readonly {
    service = exec {
        priv-lvl = 15
        idletime = 10
    }
    cmd = show {
        deny ^running-config
        deny ^startup-config
        deny ^tech-support
        permit .*
    }
    cmd = ping { permit .* }
    cmd = traceroute { permit .* }
    cmd = exit { permit .* }
}

group = backup {
    service = exec {
        priv-lvl = 15
        idletime = 5
    }
    cmd = show {
        permit ^running-config
        permit ^version
        permit ^inventory
        permit ^vlan
    }
    cmd = terminal { permit ^length permit ^width }
    cmd = exit { permit .* }
}

# ---------------------------------------------------------------
# Walnut Fork staff
# ---------------------------------------------------------------

user = gyang {
    name = "Gloria Yang"
    member = readonly
    login = des "$6$bFAbVjtUO4yhTmHD$/gQ7jUL7sJsr6oxbwtq12CAm7r../8zQzEdip1SyFcJnoVVHUm5g9TNCtJ5a504uIj2X0y0vZlc7hJ.4YoJUH/"
}

user = abegay {
    name = "Albert Begay"
    member = fieldtech
    acl = begay_sites
    login = des "$6$SteDdlSj6CJXqjQy$jXCY9Tl/9rrVUT.ayFVEO87XQSjP1dEzsK0Ln8I1LpX59b6e57sJnVGs5ltoIyjmff1HFjr89PGtSyjd86eGa."
}

# ---------------------------------------------------------------
# Blacklick
# ---------------------------------------------------------------

user = c-jarmstrong {
    name = "Justin Armstrong"
    member = netadmin
    expires = "Jul 01 2027"
    login = des "$6$BaJ0KyThskdCqf8s$RK6lBO8Wr7x1l6twnJ9KXjxhGXN71tZQAAc1XEsu7CvxadiBtmRJF/pXAbvqANzXDa8DMxNY7lqurB1CA5jUc0"
}

user = c-lsantiago {
    name = "Leticia Santiago"
    member = netadmin
    expires = "Jul 01 2027"
    login = des "$6$Pou5hL2llStm1GW2$wNSVg3TLcFtU8dxBO4JF5aGUCFgKdy3Jd6TuDtPExP2e160sEPuOWwygb20d0saxVhEMFkkWqC48fUAszoG3y."
}

# ---------------------------------------------------------------
# Pataskala Controls & Automation
# ---------------------------------------------------------------

user = c-ygilbert {
    name = "Yuki Gilbert"
    member = integrator
    acl = gilbert_switches
    expires = "Jul 01 2027"
    login = des "$6$pFX9teIYQkUuauRF$WhLZ/G5HP6st5m/2bSOq7Aa.LJjFfwDJH5pbea7YPFGLN5ihhgNp02oe9TD3kdUJ0EHgp0FJS9YLTKLl5Q0up1"
}

user = c-khanson {
    name = "Kayla Hanson"
    member = integrator
    acl = hanson_switches
    expires = "Dec 19 2026"
    login = des "$6$K1NvVEnbFYxbLbs2$ty.Q7UnzORm23r2u05Va9OL9pmqDzXCowUgOu3opDvNkm6pI6HW2cWE4Ve.zD2ndVOuQfYuJpMYIPxnPa.f5c1"
}

# ---------------------------------------------------------------
# Closed logins
# ---------------------------------------------------------------

# user = integrator1 {
#    member = integrator
#    login = des "xx"
# }
# shared login, closed 2024-03-29, do not bring back  JA

# ---------------------------------------------------------------
# Service accounts
# ---------------------------------------------------------------

# nightly config backup from wf-nms1
user = svc-oxid {
    name = "Config backup"
    member = backup
    login = des "$6$GA4Xud3dLPvcfBlt$EuN54Y2kG1XBIMmZMGu1i6ye5c9oMx9qHUZy6fojD/KYLWqXydaTQTv0OtqCH6lCzsvhroInk1ybkdTHHDmUv0"
}
```

## VAULT\_SHARE\_ONLY/Credential\_Sheets\_2026-014.pdf

[Open the file](output/VAULT_SHARE_ONLY/Credential_Sheets_2026-014.pdf) · PDF, 73 KB

```
--- page 1 of 10 ---
Walnut Fork Regional Water District
Access credentials
WF-OT-07 rev 4, section 9    Request 2026-014
Confidential
Name
Justin Armstrong
Username
c-jarmstrong
Register number
A-001
Role
Network administrator
Sites
All
Last day of access
June 30, 2027
Password set
June 30, 2026
TACACS+ password
For every router and switch.
Vhhx6@fqJPrBgCxbW2@w
Radio password
For the PTP 670 radios at all sites. Radio role: System Administrator.
s_CMN3VepEzN_Xsvu_8L
Symbols used: - hyphen   _ underscore   + plus   = equals   . period   @ at.
Never used: capital I, small L, digit 1, capital O, zero.
These passwords stay in force until the District issues the next. There is no self-service change.
Received
Justin Armstrong
Name
Signature
Date

--- page 2 of 10 ---
Walnut Fork Regional Water District
Access credentials
WF-OT-07 rev 4, section 9    Request 2026-014
Confidential
Name
Leticia Santiago
Username
c-lsantiago
Register number
A-011
Role
Network administrator
Sites
All
Last day of access
June 30, 2027
Password set
June 30, 2026
TACACS+ password
For every router and switch.
Ci.e4cqJt5k3x+rVE6dJ
Radio password
For the PTP 670 radios at all sites. Radio role: System Administrator.
Uc4btX=5ULnR+Fb5jX3P
Symbols used: - hyphen   _ underscore   + plus   = equals   . period   @ at.
Never used: capital I, small L, digit 1, capital O, zero.
These passwords stay in force until the District issues the next. There is no self-service change.
Received
Leticia Santiago
Name
Signature
Date

--- page 3 of 10 ---
Walnut Fork Regional Water District
Access credentials
WF-OT-07 rev 4, section 9    Request 2026-014
Confidential
Name
Albert Begay
Username
abegay
Register number
A-012
Role
Field technician
Sites
BPS-1, BPS-2, BPS-3, TNK-1, TNK-2, TNK-3
Last day of access
No end date
Password set
June 30, 2026
TACACS+ password
For the routers and switches at your sites.
J7H@WR@atW7ftMZp4cHu
Radio password
For the PTP 670 radios at your sites. Radio role: Read Only.
aR9o9iSf4u.d3xSRUj@d
Symbols used: - hyphen   _ underscore   + plus   = equals   . period   @ at.
Never used: capital I, small L, digit 1, capital O, zero.
These passwords stay in force until the District issues the next. There is no self-service change.
Received
Albert Begay
Name
Signature
Date

--- page 4 of 10 ---
Walnut Fork Regional Water District
Access credentials
WF-OT-07 rev 4, section 9    Request 2026-014
Confidential
Name
Yuki Gilbert
Username
c-ygilbert
Register number
A-013
Role
SCADA integrator
Sites
WTP, BPS-1, BPS-2, BPS-3, TNK-1, TNK-2, TNK-3, RWI
Last day of access
June 30, 2027
Password set
June 30, 2026
Password (TACACS+)
For the switches at your sites.
n3YjX.JatnFf7arKi_ae
Symbols used: - hyphen   _ underscore   + plus   = equals   . period   @ at.
Never used: capital I, small L, digit 1, capital O, zero.
This password stays in force until the District issues the next. There is no self-service change.
Received
Yuki Gilbert
Name
Signature
Date

--- page 5 of 10 ---
Walnut Fork Regional Water District
Access credentials
WF-OT-07 rev 4, section 9    Request 2026-014
Confidential
Name
Kayla Hanson
Username
c-khanson
Register number
A-014
Role
SCADA integrator
Sites
BPS-1, BPS-2, BPS-3, RWI
Last day of access
December 18, 2026
Password set
June 30, 2026
Password (TACACS+)
For the switches at your sites.
XxdbPnzBrx@Y7-nmDW3X
Symbols used: - hyphen   _ underscore   + plus   = equals   . period   @ at.
Never used: capital I, small L, digit 1, capital O, zero.
This password stays in force until the District issues the next. There is no self-service change.
Received
Kayla Hanson
Name
Signature
Date

--- page 6 of 10 ---
Walnut Fork Regional Water District
Break-glass envelope BG-20-05
WF-OT-07 rev 4, section 9    Request 2026-014
Confidential
Site
WTP, Walnut Fork Water Treatment Plant
Envelope number
BG-20-05
Account
wfadmin
Privilege 15 on routers and switches
Devices covered
WTP-RTR-1 Router, 10.61.20.1
WTP-SW-1 Switch, 10.61.20.11
WTP-SW-2 Switch, 10.61.20.12
Date set
June 30, 2026
Replaces
BG-20-04
Password
One password for every device listed above.
YX+GMQxT@rCB3fR9tdZt
Symbols used: - hyphen   _ underscore   + plus   = equals   . period   @ at.
Never used: capital I, small L, digit 1, capital O, zero.
This copy:
Operations Center vault
Site cabinet
Sealed by
Name
Signature
Date
Name
Signature
Date

--- page 7 of 10 ---
Walnut Fork Regional Water District
Break-glass envelope BG-31-05
WF-OT-07 rev 4, section 9    Request 2026-014
Confidential
Site
BPS-1, Refugee Road Booster Station
Envelope number
BG-31-05
Account
wfadmin
Privilege 15 on routers and switches, Security Officer on radios
Devices covered
BPS-1-RTR-1 Router, 10.61.31.1
BPS-1-SW-1 Switch, 10.61.31.11
BPS-1-PTP-1 Radio, 10.61.31.21
Date set
June 30, 2026
Replaces
BG-31-04
Password
One password for every device listed above.
t.rmfyT2x2kag.Z6XkeJ
Symbols used: - hyphen   _ underscore   + plus   = equals   . period   @ at.
Never used: capital I, small L, digit 1, capital O, zero.
This copy:
Operations Center vault
Site cabinet
Sealed by
Name
Signature
Date
Name
Signature
Date

--- page 8 of 10 ---
Walnut Fork Regional Water District
Break-glass envelope BG-33-04
WF-OT-07 rev 4, section 9    Request 2026-014
Confidential
Site
BPS-3, Mink Street Booster Station
Envelope number
BG-33-04
Account
wfadmin
Privilege 15 on routers and switches, Security Officer on radios
Devices covered
BPS-3-RTR-1 Router, 10.61.33.1
BPS-3-SW-1 Switch, 10.61.33.11
BPS-3-PTP-1 Radio, 10.61.33.21
Date set
June 30, 2026
Replaces
BG-33-03
Password
One password for every device listed above.
KV2GGejfNB_W4uD_qaR8
Symbols used: - hyphen   _ underscore   + plus   = equals   . period   @ at.
Never used: capital I, small L, digit 1, capital O, zero.
This copy:
Operations Center vault
Site cabinet
Sealed by
Name
Signature
Date
Name
Signature
Date

--- page 9 of 10 ---
Walnut Fork Regional Water District
Break-glass envelope BG-41-06
WF-OT-07 rev 4, section 9    Request 2026-014
Confidential
Site
TNK-1, Havens Corners Elevated Tank
Envelope number
BG-41-06
Account
wfadmin
Privilege 15 on routers and switches, Security Officer on radios
Devices covered
TNK-1-RTR-1 Router, 10.61.41.1
TNK-1-SW-1 Switch, 10.61.41.11
TNK-1-PTP-1 Radio, 10.61.41.21
TNK-1-PTP-2 Radio, 10.61.41.22
TNK-1-PTP-3 Radio, 10.61.41.23
Date set
June 30, 2026
Replaces
BG-41-05
Password
One password for every device listed above.
pcp33RdGM_55.wfiCZVe
Symbols used: - hyphen   _ underscore   + plus   = equals   . period   @ at.
Never used: capital I, small L, digit 1, capital O, zero.
This copy:
Operations Center vault
Site cabinet
Sealed by
Name
Signature
Date
Name
Signature
Date

--- page 10 of 10 ---
Walnut Fork Regional Water District
Break-glass envelope BG-42-05
WF-OT-07 rev 4, section 9    Request 2026-014
Confidential
Site
TNK-2, Summit Station Elevated Tank
Envelope number
BG-42-05
Account
wfadmin
Privilege 15 on routers and switches, Security Officer on radios
Devices covered
TNK-2-RTR-1 Router, 10.61.42.1
TNK-2-SW-1 Switch, 10.61.42.11
TNK-2-PTP-1 Radio, 10.61.42.21
TNK-2-PTP-2 Radio, 10.61.42.22
TNK-2-PTP-3 Radio, 10.61.42.23
TNK-2-PTP-4 Radio, 10.61.42.24
Date set
June 30, 2026
Replaces
BG-42-04
Password
One password for every device listed above.
zYZQbyMzqM3=f5aV_Nzt
Symbols used: - hyphen   _ underscore   + plus   = equals   . period   @ at.
Never used: capital I, small L, digit 1, capital O, zero.
This copy:
Operations Center vault
Site cabinet
Sealed by
Name
Signature
Date
Name
Signature
Date
```

## WF-OT-07B\_Access\_Register\_rev12.xlsx

[Open the file](output/WF-OT-07B_Access_Register_rev12.xlsx) · Excel workbook, 12 KB

**Sheet: Accounts**

| Walnut Fork Regional Water District |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WF-OT-07B  OT Network Access Register    Rev 12    2026-06-30 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Reg. no. | Username | Person or purpose | Organization | Role | TACACS+ group | Sites | Radio role | First issued | Last day of access | Password set | Status | Closed on | Last request | Remarks |
| A-001 | c-jarmstrong | Justin Armstrong | Blacklick Microwave &amp; Network Services | Network administrator | netadmin | All | System Administrator | 2024-01-16 | 2027-06-30 | 2026-06-30 | Open |   | 2026-014 | Renewed 2026-07-01 |
| A-002 | integrator1 | Shared login, Corrigan | Corrigan Controls | SCADA integrator | integrator | All |   | 2024-01-16 |   | 2024-01-16 | Closed | 2024-03-29 | 2024-004 | Shared. Replaced by A-007, A-008 |
| A-003 | fieldtech2 | Shared login, van tablet | Walnut Fork RWD | Field technician | fieldtech | All | Read Only | 2024-01-16 |   | 2024-01-16 | Closed | 2024-03-29 | 2024-004 | Shared. Replaced by A-006. Leftover logins on BPS-1-RTR-1, BPS-3-SW-1, BPS-3-PTP-1, TNK-3-PTP-1 removed 2026-06-30, request 2026-014 |
| A-004 | gyang | Gloria Yang | Walnut Fork RWD | Read only | readonly | All | Read Only | 2024-01-16 |   | 2026-01-20 | Open |   | 2026-002 |   |
| A-005 | svc-oxid | Config backup, wf-nms1 | Walnut Fork RWD | Service | backup | All |   | 2024-01-16 |   | 2025-03-11 | Open |   | 2025-004 | Routers and switches only. Owner J. Armstrong |
| A-006 | dcarr | Douglas Carr | Walnut Fork RWD | Field technician | fieldtech | BPS-1, BPS-2, TNK-1, TNK-2 | Read Only | 2024-03-29 | 2026-06-30 | 2026-03-24 | Closed | 2026-06-30 | 2026-014 | Retired. Local login on TNK-2-RTR-1 removed with the account |
| A-007 | c-bstephens | Benjamin Stephens | Corrigan Controls | SCADA integrator | integrator | WTP, BPS-1, BPS-2, BPS-3, TNK-1, TNK-2, TNK-3, RWI |   | 2024-03-29 | 2026-06-30 | 2025-07-01 | Closed | 2026-06-30 | 2026-014 | Radio Read Only at TNK-1 and TNK-2 for path realignment, Oct 2024, request 2024-013. Radio accounts removed 2026-06-30 |
| A-008 | c-msimmons | Marvin Simmons | Corrigan Controls | SCADA integrator | integrator | WTP, BPS-1, BPS-2, BPS-3, TNK-1, TNK-2, TNK-3, RWI |   | 2024-03-29 | 2026-06-30 | 2025-07-01 | Closed | 2026-06-30 | 2026-014 | Contract ended |
| A-009 | corrigan | Shared local login on switches | Corrigan Controls | SCADA integrator | (local) | WTP, BPS-2, TNK-3, RWI |   | 2024-04-15 |   | 2024-04-15 | Closed | 2024-12-20 | 2024-017 | Commissioning only. Leftover logins on WTP-SW-1, WTP-SW-2, BPS-2-SW-1, TNK-3-SW-1, RWI-SW-1 removed 2026-06-30, request 2026-014 |
| A-010 | svc-corrigan | Port status poller, SCADA gateway | Corrigan Controls | Service | readonly | WTP, BPS-1, BPS-2, BPS-3, TNK-1, TNK-2, TNK-3, RWI |   | 2024-07-01 | 2026-06-30 | 2025-07-01 | Closed | 2026-06-30 | 2026-014 | Owner B. Stephens. Contract ended |
| A-011 | c-lsantiago | Leticia Santiago | Blacklick Microwave &amp; Network Services | Network administrator | netadmin | All | System Administrator | 2024-09-09 | 2027-06-30 | 2026-06-30 | Open |   | 2026-014 | Renewed 2026-07-01. Field technician until 2026-06-30 |
| A-012 | abegay | Albert Begay | Walnut Fork RWD | Field technician | fieldtech | BPS-1, BPS-2, BPS-3, TNK-1, TNK-2, TNK-3 | Read Only | 2025-06-17 |   | 2026-06-30 | Open |   | 2026-014 | Read only at all sites until 2026-06-30 |
| A-013 | c-ygilbert | Yuki Gilbert | Pataskala Controls &amp; Automation | SCADA integrator | integrator | WTP, BPS-1, BPS-2, BPS-3, TNK-1, TNK-2, TNK-3, RWI |   | 2026-07-01 | 2027-06-30 | 2026-06-30 | Open |   | 2026-014 | Contract to 2028-06-30, renewal due 2027-06-30 |
| A-014 | c-khanson | Kayla Hanson | Pataskala Controls &amp; Automation | SCADA integrator | integrator | BPS-1, BPS-2, BPS-3, RWI |   | 2026-07-01 | 2026-12-18 | 2026-06-30 | Open |   | 2026-014 |   |

**Sheet: Break-glass**

| Walnut Fork Regional Water District |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Local account wfadmin, one password per site    Rev 12    2026-06-30 |   |   |   |   |   |   |
| Site code | Site | Envelope | Password set | Set because | Routers and switches | Radios |
| 10 | OPS | BG-10-05 | 2025-11-18 | Annual | 3 | 1 |
| 20 | WTP | BG-20-05 | 2026-06-30 | Holder left, 6.2(a) | 3 | 0 |
| 31 | BPS-1 | BG-31-05 | 2026-06-30 | Holder left, 6.2(a) | 2 | 1 |
| 32 | BPS-2 | BG-32-04 | 2026-01-22 | Annual | 2 | 1 |
| 33 | BPS-3 | BG-33-04 | 2026-06-30 | Annual | 2 | 1 |
| 41 | TNK-1 | BG-41-06 | 2026-06-30 | Holder left, 6.2(a) | 2 | 3 |
| 42 | TNK-2 | BG-42-05 | 2026-06-30 | Holder left, 6.2(a) | 2 | 4 |
| 43 | TNK-3 | BG-43-03 | 2025-10-02 | Annual | 2 | 1 |
| 50 | RWI | BG-50-03 | 2025-10-02 | Annual | 2 | 0 |

**Sheet: Devices**

| Walnut Fork Regional Water District |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Devices on the OT network    Rev 12    2026-06-30 |   |   |   |   |   |   |   |
| Device | Site | Site name | Type | Model | Management address | Link to | Login |
| OPS-RTR-1 | OPS | Operations Center, Etna | Router | Cisco C8200L-1N-4T | 10.61.10.1 |   | TACACS+, local fallback |
| OPS-SW-1 | OPS | Operations Center, Etna | Switch | Cisco C9300-24T | 10.61.10.11 |   | TACACS+, local fallback |
| OPS-SW-2 | OPS | Operations Center, Etna | Switch | Cisco C9300-24T | 10.61.10.12 |   | TACACS+, local fallback |
| OPS-PTP-1 | OPS | Operations Center, Etna | Radio | Cambium PTP 670 | 10.61.10.21 | TNK-1 | Local only |
| WTP-RTR-1 | WTP | Walnut Fork Water Treatment Plant | Router | Cisco C8200L-1N-4T | 10.61.20.1 |   | TACACS+, local fallback |
| WTP-SW-1 | WTP | Walnut Fork Water Treatment Plant | Switch | Cisco C9300-24T | 10.61.20.11 |   | TACACS+, local fallback |
| WTP-SW-2 | WTP | Walnut Fork Water Treatment Plant | Switch | Cisco C9300-24T | 10.61.20.12 |   | TACACS+, local fallback |
| BPS-1-RTR-1 | BPS-1 | Refugee Road Booster Station | Router | Cisco IR1101-K9 | 10.61.31.1 |   | TACACS+, local fallback |
| BPS-1-SW-1 | BPS-1 | Refugee Road Booster Station | Switch | Cisco IE-3300-8T2S | 10.61.31.11 |   | TACACS+, local fallback |
| BPS-1-PTP-1 | BPS-1 | Refugee Road Booster Station | Radio | Cambium PTP 670 | 10.61.31.21 | TNK-1 | Local only |
| BPS-2-RTR-1 | BPS-2 | Palmer Road Booster Station | Router | Cisco IR1101-K9 | 10.61.32.1 |   | TACACS+, local fallback |
| BPS-2-SW-1 | BPS-2 | Palmer Road Booster Station | Switch | Cisco IE-3300-8T2S | 10.61.32.11 |   | TACACS+, local fallback |
| BPS-2-PTP-1 | BPS-2 | Palmer Road Booster Station | Radio | Cambium PTP 670 | 10.61.32.21 | TNK-2 | Local only |
| BPS-3-RTR-1 | BPS-3 | Mink Street Booster Station | Router | Cisco IR1101-K9 | 10.61.33.1 |   | TACACS+, local fallback |
| BPS-3-SW-1 | BPS-3 | Mink Street Booster Station | Switch | Cisco IE-3300-8T2S | 10.61.33.11 |   | TACACS+, local fallback |
| BPS-3-PTP-1 | BPS-3 | Mink Street Booster Station | Radio | Cambium PTP 670 | 10.61.33.21 | TNK-2 | Local only |
| TNK-1-RTR-1 | TNK-1 | Havens Corners Elevated Tank | Router | Cisco IR1101-K9 | 10.61.41.1 |   | TACACS+, local fallback |
| TNK-1-SW-1 | TNK-1 | Havens Corners Elevated Tank | Switch | Cisco IE-3300-8T2S | 10.61.41.11 |   | TACACS+, local fallback |
| TNK-1-PTP-1 | TNK-1 | Havens Corners Elevated Tank | Radio | Cambium PTP 670 | 10.61.41.21 | OPS | Local only |
| TNK-1-PTP-2 | TNK-1 | Havens Corners Elevated Tank | Radio | Cambium PTP 670 | 10.61.41.22 | BPS-1 | Local only |
| TNK-1-PTP-3 | TNK-1 | Havens Corners Elevated Tank | Radio | Cambium PTP 670 | 10.61.41.23 | TNK-2 | Local only |
| TNK-2-RTR-1 | TNK-2 | Summit Station Elevated Tank | Router | Cisco IR1101-K9 | 10.61.42.1 |   | TACACS+, local fallback |
| TNK-2-SW-1 | TNK-2 | Summit Station Elevated Tank | Switch | Cisco IE-3300-8T2S | 10.61.42.11 |   | TACACS+, local fallback |
| TNK-2-PTP-1 | TNK-2 | Summit Station Elevated Tank | Radio | Cambium PTP 670 | 10.61.42.21 | TNK-1 | Local only |
| TNK-2-PTP-2 | TNK-2 | Summit Station Elevated Tank | Radio | Cambium PTP 670 | 10.61.42.22 | BPS-2 | Local only |
| TNK-2-PTP-3 | TNK-2 | Summit Station Elevated Tank | Radio | Cambium PTP 670 | 10.61.42.23 | BPS-3 | Local only |
| TNK-2-PTP-4 | TNK-2 | Summit Station Elevated Tank | Radio | Cambium PTP 670 | 10.61.42.24 | TNK-3 | Local only |
| TNK-3-RTR-1 | TNK-3 | Watkins Road Elevated Tank | Router | Cisco IR1101-K9 | 10.61.43.1 |   | TACACS+, local fallback |
| TNK-3-SW-1 | TNK-3 | Watkins Road Elevated Tank | Switch | Cisco IE-3300-8T2S | 10.61.43.11 |   | TACACS+, local fallback |
| TNK-3-PTP-1 | TNK-3 | Watkins Road Elevated Tank | Radio | Cambium PTP 670 | 10.61.43.21 | TNK-2 | Local only |
| RWI-RTR-1 | RWI | Raw Water Intake | Router | Cisco IR1101-K9 | 10.61.50.1 |   | TACACS+, local fallback |
| RWI-SW-1 | RWI | Raw Water Intake | Switch | Cisco IE-3300-8T2S | 10.61.50.11 |   | TACACS+, local fallback |

**Sheet: Revisions**

| Walnut Fork Regional Water District |   |   |   |   |
|---|---|---|---|---|
| Register revisions |   |   |   |   |
| Rev | Date | Request | Change | Issued by |
| 1 | 2024-01-16 | 2024-001 | First issue | G. Yang |
| 2 | 2024-03-29 | 2024-004 | Shared logins closed, named accounts opened | G. Yang |
| 3 | 2024-04-15 | 2024-006 | A-009 opened | G. Yang |
| 4 | 2024-07-01 | 2024-009 | A-010 opened | G. Yang |
| 5 | 2024-09-09 | 2024-012 | A-011 opened | G. Yang |
| 6 | 2024-12-20 | 2024-017 | A-009 closed | G. Yang |
| 7 | 2025-03-11 | 2025-004 | svc-oxid password | G. Yang |
| 8 | 2025-06-17 | 2025-009 | A-012 opened | G. Yang |
| 9 | 2025-07-01 | 2025-011 | Annual renewals | G. Yang |
| 10 | 2026-01-22 | 2026-002 | gyang password. Break-glass sheet brought up to date from the vault log | G. Yang |
| 11 | 2026-03-24 | 2026-006 | dcarr password | G. Yang |
| 12 | 2026-06-30 | 2026-014 | A-013 and A-014 opened. A-006, A-007, A-008 and A-010 closed. A-001 and A-011 renewed, A-011 now network administrator. A-012 now field technician, new password by age. Leftover local logins of A-003, A-006, A-007 and A-009 removed from devices. Break-glass passwords changed at WTP, BPS-1, BPS-3, … | G. Yang |
