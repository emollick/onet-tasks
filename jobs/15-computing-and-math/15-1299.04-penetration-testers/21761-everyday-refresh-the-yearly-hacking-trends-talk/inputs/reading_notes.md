# Reading notes, team notebook

Export: 3/13/2026. Everything since last year's member meeting, oldest first.
Initials: CJ Caleb, JP Justin, JB Jamal. Dates are when we read it.

---

**2025-03-24 | CrowdStrike Global Threat Report 2025 | CJ**
Covers 2024. Voice phishing up 442% from first half to second half of the year. 79% of what they detected used no malware, just logins and normal tools. Average time from first foothold to moving to another machine: 48 min. Fastest 51 seconds.
> They count intrusions at big companies. Direction matters more to us than the number.

**2025-04-24 | Verizon DBIR 2025 | JP**
12,195 confirmed breaches. Ways in: stolen credentials 22%, exploited vulnerabilities 20% (up by about a third), phishing 16%. Edge devices and VPNs were 22% of the exploited-vulnerability cases, 3% the year before. Only about 54% of those edge flaws got fully fixed, median 32 days. Third party involved in 30%, was 15%. Ransomware in 44% of breaches, and hits small orgs much harder than large ones.
> 32 days to patch a firewall is about what our members do.

**2025-04-25 | M-Trends 2025 (Mandiant) | CJ**
Exploits are still #1 at 33%, stolen credentials now #2 at 16%, email phishing 14%. Median time before anyone notices 11 days, was 10.
> Different mix from ours. They get called to the big, bad ones. Ours are mostly mailboxes.

**2025-04-28 | FBI IC3 annual report for 2024 | JB**
$16.6 billion in reported losses, up 33%. Business email compromise $2.77 billion.

**2025-05-14 | Marks & Spencer, Co-op, Harrods (UK) | CJ**
Retailers hit around Easter. M&S online orders down for weeks. Reporting points to callers impersonating staff to the help desk.
> Same play as MGM in 2023. Starting to hear about it at small shops too. Had our first 2025 one this month.

**2025-06-11 | NorCal Local Government Security Roundtable, June call | JB**
14 agencies on. 5 had a help desk call attempt since January, 2 of those worked. Both that worked used an outside IT company. 9 had seen fake CAPTCHA pages. Nobody else had seen a push-bombing case this year; everyone put that down to number matching.

**2025-06-27 | ESET Threat Report H1 2025 | JP**
ClickFix (fake error or CAPTCHA, "paste this to fix it") up 517% from the half-year before. Second most common attack vector they block, after phishing.
> Matches what we see. Filters miss it because there is no attachment and the user runs the command.

**2025-06-30 | FileFix write-up (mr.d0x) | JP**
Same trick, using the File Explorer address bar instead of the Run box.
> So "block Win+R" helps but is not the whole answer.

**2025-07-01 | Varonis on Direct Send abuse in Microsoft 365 | JP**
Mail that looks like it's from your own copier or your own staff, sent with no login at all. 70+ orgs since May. Microsoft has a setting to reject it.

**2025-07-11 | Citrix Bleed 2, CVE-2025-5777 | CJ**
On CISA's known exploited list. Leaks session tokens, so MFA doesn't help.
> Checked. No member runs NetScaler.

**2025-07-22 | SharePoint "ToolShell", CVE-2025-53770 | CJ**
On-prem SharePoint only. Exploited before there was a patch.
> Two members had on-prem. Both offline by 7/21, no sign of access.

**2025-07-30 | CISA/FBI Scattered Spider advisory, July update | CJ**
They call as employees to get passwords reset and MFA moved to a new device. Also pose as IT to the employee. Advice: phishing-resistant MFA and a real identity check at the help desk.

**2025-08-01 | City of St. Paul, MN | JB**
Attack found 7/25. City shut its own network down, governor sent the National Guard cyber team. City didn't pay.

**2025-08-07 | SonicWall / Akira | JP**
SonicWall says the summer wave on Gen 7 firewalls tracks to last year's flaw (CVE-2024-40766) plus local passwords carried over from old boxes and never reset.
> 11 members on SonicWall. Sent all of them the reset steps 8/8. (added 9/2: one got hit in August before they had done it)

**2025-08-15 | Norway dam | JB**
Norwegian police tied the April opening of a dam valve at Bremanger to pro-Russian hackers. Valve open about four hours, no damage. Weak password on an internet-facing panel.
> Good one for the water people. Nothing clever about it.

**2025-08-28 | Salesloft Drift | CJ**
Stolen app tokens from a chat add-on used to pull Salesforce data out of 700+ companies. No password, no MFA prompt.
> None of our members use it. Same idea as the app consent one though.

**2025-09-09 | npm packages (chalk, debug) | JP**
Maintainer phished, bad versions up for a couple of hours. Then a worm a week later.
> Interesting to us, not to a fire chief.

**2025-09-29 | CISA emergency directive 25-03, Cisco ASA | CJ**
Two flaws used together, survives reboot on older boxes. Federal agencies told to check and patch or unplug.
> 3 members on ASA. All patched by 10/3, two units past end of support are being replaced.

**2025-10-01 | MS-ISAC funding | JB**
Federal money for MS-ISAC ended 9/30. Now paid membership.
> Small districts that leaned on the free stuff will ask us about this. Deepa has the dues comparison.

**2025-10-10 | Microsoft, "payroll pirates" | JP**
University staff phished, then direct deposit changed in the HR system. Inbox rules hide the change notices. 11 accounts at three universities, used to send phish to nearly 6,000 addresses at 25 universities.
> Exactly what we got called on six days later. (added 10/17)

**2025-10-10 | SonicWall cloud backups | JP**
First said fewer than 5% of customers, now says everyone who used the cloud backup had firewall configs taken.

**2025-10-17 | Microsoft Digital Defense Report 2025 | CJ**
ClickFix was the top way in for their hunting team's notifications, 47%. Phishing 35%. More than 97% of identity attacks are still plain password guessing. Phishing-resistant MFA stops over 99% of identity attacks.
> 97% of attempts, not of break-ins. In our own log guessing hardly ever works any more.

**2025-10-22 | NorCal Roundtable, October call | JB**
16 agencies on. 11 have had a help desk call attempt this year, 5 worked. Four agencies now do call-back on the number in the HR file and none of the four has been beaten since. QR codes: "still see a few, filters catch most now."

**2025-10-30 | Canadian Cyber Centre alert | JB**
Activists got at internet-facing controls: a water utility's pressure settings, an oil and gas tank gauge, a farm grain dryer. Opportunists looking for attention.

**2025-11-06 | Nevada after-action report | CJ**
State-wide outage began 8/24. Started in May when an employee downloaded a fake version of an admin tool from a lookalike site. 28 days to restore, about 90% of the data recovered, no ransom paid.

**2025-11-14 | News coverage of AI-run intrusions | JB**
State-backed group had an AI tool do most of the hands-on steps against about 30 targets, with a few successes. It also made things up, which slowed them down.
> Members will ask about AI. What we can actually point to: the emails have no typos any more, and the callers have done their homework. No voice clone confirmed in our log.

**2025-12-04 | React2Shell, CVE-2025-55182 | JP**
Web framework flaw, very bad, exploited within days.
> Checked member sites. Two vendors affected, both patched by 12/8.

**2025-12-10 | Joint advisory on pro-Russia hacktivists (CISA, FBI, others) | JB**
Getting into water, food and energy controls through remote screens (VNC) left open to the internet with weak or default passwords. Advice: take it off the internet, change defaults, be able to run by hand.
> Reads like our last three pump-side cases.

**2025-12-19 | Proofpoint on device code phishing | JP**
Sharp rise since September, criminals as well as state groups. Victim types a code on the real Microsoft page, so "check the web address" doesn't help.
> Can be switched off for the tenant if nobody needs it. Usually nobody does. Some meeting-room screens do.

**2026-01-14 | NorCal Roundtable, January call | JB**
17 agencies on. Device code lures at 6. Two agencies saw attackers call the employee and the help desk on the same afternoon.

**2026-02-05 | Our own retests, winter | JP**
Went back to 5 members that had moved finance and HR to security keys. Our fake sign-in page got nothing from anyone with a key. Got in at 2 of the 5 through someone who didn't have one. (Free rechecks, so not in the results file.)

**2026-02-18 | NorCal Roundtable, February call | JB**
Tax season, W-2 requests again, now from real hacked mailboxes. Vendor bank changes: 3 agencies paid a fake one since December, all three had called the number printed in the email.

**2026-03-05 | Member MFA survey | JB**
59 of 64 answered. MFA on all mailboxes: 51. Security keys or passkeys for anyone at all: 9. Written rule for the IT help desk to call back before a reset: 14. Know whether device code sign-in is off: 6. Second approver on vendor bank changes: 38.
