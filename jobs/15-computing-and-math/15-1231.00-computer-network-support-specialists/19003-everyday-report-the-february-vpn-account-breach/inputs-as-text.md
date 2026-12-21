# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ADM-14\_Incident\_Procedure.docx

[Open the file](inputs/ADM-14_Incident_Procedure.docx) · Word document, 39 KB

#### 1. Purpose and scope

This procedure covers any breach, or attempted breach, of systems run by the Cooperative office: the firewall and VPN, Windows servers, the integrated library system (ILS), the public catalog and backups. It also covers member library accounts used on those systems.

#### 2. Terms

2.1 **Attempted breach.** Hostile activity that did not gain access to an account, system or file.

2.2 **Breach.** Any use of an account, system or file by someone not entitled to it.

2.3 **Discovery.** The time a Cooperative employee first recognized the activity as possibly hostile.

2.4 **Containment.** The time the intruder could no longer use the access gained.

2.5 **Personal data.** Patron or employee information tied to a named person. Patron records are confidential under the Michigan Library Privacy Act, MCL 397.601 to 397.606.

#### 3. Levels

Assign one level, the highest that applies.

| **Level** | **Description**                                                                                                                         |
|-----------|-----------------------------------------------------------------------------------------------------------------------------------------|
| 1         | Attempted breach only.                                                                                                                  |
| 2         | Breach. No personal data opened.                                                                                                        |
| 3         | Breach. Personal data opened or copied, all of it belonging to one member library or to the Cooperative office.                         |
| 4         | Breach. Personal data of more than one library opened or copied, or the ILS, catalog or domain controller taken over or out of service. |

#### 4. Notice

Times run from discovery.

| **Level** | **Who**                           | **When**                                              |
|-----------|-----------------------------------|-------------------------------------------------------|
| 2 and up  | Director, TLC                     | Same business day, by phone                           |
| 3 and up  | Director of each library affected | One business day by phone; written report when issued |
| 3 and up  | Cyber insurance carrier           | 72 hours, with the written report                     |
| 4         | Board chair                       | Same business day                                     |

Letters to individuals are decided by the Director with counsel. The Michigan Identity Theft Protection Act, MCL 445.72, can require them when a name is exposed together with a Social Security number, a driver license or state ID number, or a financial account number with its access code. The report states whether any file opened holds such a combination, which file, and how many records. It does not give a legal opinion.

#### 5. Written report

The Network Support Specialist prepares the report. It has these sections, in this order:

5.1 **Summary.** One page or less, in plain language. What happened, whether it was a breach, what was opened, whether it is over, and the decisions needed from the Director.

5.2 **Classification.** Level and the reason for it. Times of first hostile activity, first unauthorized access, discovery and containment.

5.3 **Timeline.** The main events in order.

5.4 **How access was gained.** Method, account, and the control that was missing or failed.

5.5 **What was reached.** Accounts, servers and files. For each file holding personal data: name, kind of data and record count. State what was not reached and the evidence for that.

5.6 **What was tried and failed.** Both by the intruder once inside and by others from outside.

5.7 **Containment.** What has been done, by whom and when. What is still open.

5.8 **Recommendations.** Each with an owner, a due date and the finding it answers.

5.9 **Limits of the evidence.** What the logs cannot show.

#### 6. Evidence

6.1 Give all times in Eastern time, 24-hour clock, with the date.

6.2 Tie each finding to its source: file name plus the tunnel ID (VPN log), session ID (traffic log), computer and event record ID (Windows), incident serial number (IPS) or time stamp (web log).

6.3 Keep the original exports unchanged. They are retained three years.

6.4 Keep observed facts apart from conclusions drawn from them.

#### 7. After the report

The Systems Manager reviews open recommendations at the weekly staff meeting until each is closed. The report is filed with the ticket.

## fw01\_ips.log

[Open the file](inputs/fw01_ips.log) · log, 141 KB

```
date=2026-02-05 time=07:46:32 devname="TLC-FW01" devid="FG100FTK23014788" eventtime=1770295592506469382 tz="-0500" logid="0419016384" type="utm" subtype="ips" eventtype="signature" level="alert" vd="root" severity="high" srcip=198.19.230.14 srccountry="United Kingdom" dstip=10.20.30.31 dstcountry="Reserved" srcintf="wan1" srcintfrole="wan" dstintf="DMZ" dstintfrole="dmz" sessionid=48132625 action="dropped" proto=6 service="HTTPS" policyid=30 policyname="WAN-to-OPAC" attack="HTTP.URI.SQL.Injection" srcport=63681 dstport=443 hostname="catalog.thornapplelibcoop.org" url="/record?id=1%20AND%20SLEEP(5)" direction="outgoing" attackid=15621 profile="OPAC-protect" ref="http://www.fortinet.com/ids/VID15621" incidentserialno=1402125279 msg="applications: HTTP.URI.SQL.Injection"
date=2026-02-05 time=12:43:28 devname="TLC-FW01" devid="FG100FTK23014788" eventtime=1770313408238817030 tz="-0500" logid="0419016384" type="utm" subtype="ips" eventtype="signature" level="alert" vd="root" severity="critical" srcip=198.18.177.3 srccountry="India" dstip=10.20.30.31 dstcountry="Reserved" srcintf="wan1" srcintfrole="wan" dstintf="DMZ" dstintfrole="dmz" sessionid=48142642 action="dropped" proto=6 service="HTTPS" policyid=30 policyname="WAN-to-OPAC" attack="PHPUnit.Eval-stdin.PHP.Remote.Code.Execution" srcport=58015 dstport=443 hostname="catalog.thornapplelibcoop.org" url="/lib/phpunit/phpunit/src/Util/PHP/eval-stdin.php" direction="outgoing" attackid=45765 profile="OPAC-protect" ref="http://www.fortinet.com/ids/VID45765" incidentserialno=1402125312 msg="applications: PHPUnit.Eval-stdin.PHP.Remote.Code.Execution"
date=2026-02-05 time=12:43:30 devname="TLC-FW01" devid="FG100FTK23014788" eventtime=1770313410553304263 tz="-0500" logid="0419016384" type="utm" subtype="ips" eventtype="signature" level="alert" vd="root" severity="critical" srcip=198.18.177.3 srccountry="India" dstip=10.20.30.31 dstcountry="Reserved" srcintf="wan1" srcintfrole="wan" dstintf="DMZ" dstintfrole="dmz" sessionid=48143069 action="dropped" proto=6 service="HTTPS" policyid=30 policyname="WAN-to-OPAC" attack="PHPUnit.Eval-stdin.PHP.Remote.Code.Execution" srcport=58639 dstport=443 hostname="catalog.thornapplelibcoop.org" url="/vendor/phpunit/phpunit/src/Util/PHP/eval-stdin.php" direction="outgoing" attackid=45765 profile="OPAC-protect" ref="http://www.fortinet.com/ids/VID45765" incidentserialno=1402125349 msg="applications: PHPUnit.Eval-stdin.PHP.Remote.Code.Execution"
date=2026-02-05 time=12:43:31 devname="TLC-FW01" devid="FG100FTK23014788" eventtime=1770313411808905551 tz="-0500" logid="0419016384" type="utm" subtype="ips" eventtype="signature" level="alert" vd="root" severity="critical" srcip=198.18.177.3 srccountry="India" dstip=10.20.30.31 dstcountry="Reserved" srcintf="wan1" srcintfrole="wan" dstintf="DMZ" dstintfrole="dmz" sessionid=48143705 action="dropped" proto=6 service="HTTPS" policyid=30 policyname="WAN-to-OPAC" attack="PHPUnit.Eval-stdin.PHP.Remote.Code.Execution" srcport=61446 dstport=443 hostname="catalog.thornapplelibcoop.org" url="/phpunit/src/Util/PHP/eval-stdin.php" direction="outgoing" attackid=45765 profile="OPAC-protect" ref="http://www.fortinet.com/ids/VID45765" incidentserialno=1402125379 msg="applications: PHPUnit.Eval-stdin.PHP.Remote.Code.Execution"
date=2026-02-05 time=12:43:34 devname="TLC-FW01" devid="FG100FTK23014788" eventtime=1770313414533913172 tz="-0500" logid="0419016384" type="utm" subtype="ips" eventtype="signature" level="alert" vd="root" severity="critical" srcip=198.18.177.3 srccountry="India" dstip=10.20.30.31 dstcountry="Reserved" srcintf="wan1" srcintfrole="wan" dstintf="DMZ" dstintfrole="dmz" sessionid=48145933 action="dropped" proto=6 service="HTTPS" policyid=30 policyname="WAN-to-OPAC" attack="PHPUnit.Eval-stdin.PHP.Remote.Code.Execution" srcport=50417 dstport=443 hostname="catalog.thornapplelibcoop.org" url="/vendor/phpunit/phpunit/src/Util/PHP/eval-stdin.php" direction="outgoing" attackid=45765 profile="OPAC-protect" ref="http://www.fortinet.com/ids/VID45765" incidentserialno=1402125409 msg="applications: PHPUnit.Eval-stdin.PHP.Remote.Code.Execution"
date=2026-02-05 time=12:43:35 devname="TLC-FW01" devid="FG100FTK23014788" eventtime=1770313415582056564 tz="-0500" logid="0419016384" type="utm" subtype="ips" eventtype="signature" level="alert" vd="root" severity="critical" srcip=198.18.177.3 srccountry="India" dstip=10.20.30.31 dstcountry="Reserved" srcintf="wan1" srcintfrole="wan" dstintf="DMZ" dstintfrole="dmz" sessionid=48147254 action="dropped" proto=6 service="HTTPS" policyid=30 policyname="WAN-to-OPAC" attack="PHPUnit.Eval-stdin.PHP.Remote.Code.Execution" srcport=50616 dstport=443 hostname="catalog.thornapplelibcoop.org" url="/lib/phpunit/phpunit/src/Util/PHP/eval-stdin.php" direction="outgoing" attackid=45765 profile="OPAC-protect" ref="http://www.fortinet.com/ids/VID45765" incidentserialno=1402125453 msg="applications: PHPUnit.Eval-stdin.PHP.Remote.Code.Execution"
date=2026-02-05 time=19:35:58 devname="TLC-FW01" devid="FG100FTK23014788" eventtime=1770338158176167463 tz="-0500" logid="0419016384" type="utm" subtype="ips" eventtype="signature" level="alert" vd="root" severity="high" srcip=198.19.230.14 srccountry="United Kingdom" dstip=10.20.30.31 dstcountry="Reserved" srcintf="wan1" srcintfrole="wan" dstintf="DMZ" dstintfrole="dmz" sessionid=48171069 action="dropped" proto=6 service="HTTPS" policyid=30 policyname="WAN-to-OPAC" attack="HTTP.URI.SQL.Injection" srcport=62149 dstport=443 hostname="catalog.thornapplelibcoop.org" url="/search?q=%27%20OR%201%3D1--" direction="outgoing" attackid=15621 profile="OPAC-protect" ref="http://www.fortinet.com/ids/VID15621" incidentserialno=1402125485 msg="applications: HTTP.URI.SQL.Injection"
date=2026-02-05 time=19:36:01 devname="TLC-FW01" devid="FG100FTK23014788" eventtime=1770338161257054092 tz="-0500" logid="0419016384" type="utm" subtype="ips" eventtype="signature" level="alert" vd="root" severity="high" srcip=198.19.230.14 srccountry="United Kingdom" dstip=10.20.30.31 dstcountry="Reserved" srcintf="wan1" srcintfrole="wan" dstintf="DMZ" dstintfrole="dmz" sessionid=48172176 action="dropped" proto=6 service="HTTPS" policyid=30 policyname="WAN-to-OPAC" attack="HTTP.URI.SQL.Injection" srcport=61201 dstport=443 hostname="catalog.thornapplelibcoop.org" url="/record?id=1%20AND%20SLEEP(5)" direction="outgoing" attackid=15621 profile="OPAC-protect" ref="http://www.fortinet.com/ids/VID15621" incidentserialno=1402125501 msg="applications: HTTP.URI.SQL.Injection"
date=2026-02-05 time=19:36:03 devname="TLC-FW01" devid="FG100FTK23014788" eventtime=1770338163687053408 tz="-0500" logid="0419016384" type="utm" subtype="ips" eventtype="signature" level="alert" vd="root" severity="high" srcip=198.19.230.14 srccountry="United Kingdom" dstip=10.20.30.31 dstcountry="Reserved" srcintf="wan1" srcintfrole="wan" dstintf="DMZ" dstintfrole="dmz" sessionid=48173090 action="dropped" proto=6 service="HTTPS" policyid=30 policyname="WAN-to-OPAC" attack="HTTP.URI.SQL.Injection" srcport=53113 dstport=443 hostname="catalog.thornapplelibcoop.org" url="/search?q=%27%20OR%201%3D1--" direction="outgoing" attackid=15621 profile="OPAC-protect" ref="http://www.fortinet.com/ids/VID15621" incidentserialno=1402125539 msg="applications: HTTP.URI.SQL.Injection"
date=2026-02-05 time=19:36:06 devname="TLC-FW01" devid="FG100FTK23014788" eventtime=1770338166333199379 tz="-0500" logid="0419016384" type="utm" subtype="ips" eventtype="signature" level="alert" vd="root" severity="high" srcip=198.19.230.14 srccountry="United Kingdom" dstip=10.20.30.31 dstcountry="Reserved" srcintf="wan1" srcintfrole="wan" dstintf="DMZ" dstintfrole="dmz" sessionid=48173890 action="dropped" proto=6 service="HTTPS" policyid=30 policyname="WAN-to-OPAC" attack="HTTP.URI.SQL.Injection" srcport=61088 dstport=443 hostname="catalog.thornapplelibcoop.org" url="/search?q=1%27%20UNION%20SELECT%20NULL--" direction="outgoing" attackid=15621 profile="OPAC-protect" ref="http://www.fortinet.com/ids/VID15621" incidentserialno=1402125572 msg="applications: HTTP.URI.SQL.Injection"
date=2026-02-05 time=19:36:09 devname="TLC-FW01" devid="FG100FTK23014788" eventtime=1770338169108085697 tz="-0500" logid="0419016384" type="utm" subtype="ips" eventtype="signature" level="alert" vd="root" severity="high" srcip=198.19.230.14 srccountry="United Kingdom" dstip=10.20.30.31 dstcountry="Reserved" srcintf="wan1" srcintfrole="wan" dstintf="DMZ" dstintfrole="dmz" sessionid=48175613 action="dropped" proto=6 service="HTTPS" policyid=30 policyname="WAN-to-OPAC" attack="HTTP.URI.SQL.Injection" srcport=60515 dstport=443 hostname="catalog.thornapplelibcoop.org" url="/search?q=%27%20OR%201%3D1--" direction="outgoing" attackid=15621 profile="OPAC-protect" ref="http://www.fortinet.com/ids/VID15621" incidentserialno=1402125620 msg="applications: HTTP.URI.SQL.Injection"
date=2026-02-05 time=19:36:10 devname="TLC-FW01" devid="FG100FTK23014788" eventtime=1770338170127195628 tz="-0500" logid="0419016384" type="utm" subtype="ips" eventtype="signature" level="alert" vd="root" severity="high" srcip=198.19.230.14 srccountry="United Kingdom" dstip=10.20.30.31 dstcountry="Reserved" srcintf="wan1" srcintfrole="wan" dstintf="DMZ" dstintfrole="dmz" sessionid=48176820 action="dropped" proto=6 service="HTTPS" policyid=30 policyname="WAN-to-OPAC" attack="HTTP.URI.SQL.Injection" srcport=54961 dstport=443 hostname="catalog.thornapplelibcoop.org" url="/record?id=1%20AND%20SLEEP(5)" direction="outgoing" attackid=15621 profile="OPAC-protect" ref="http://www.fortinet.com/ids/VID15621" incidentserialno=1402125627 msg="applications: HTTP.URI.SQL.Injection"
date=2026-02-05 time=19:36:13 devname="TLC-FW01" devid="FG100FTK23014788" eventtime=1770338173252100313 tz="-0500" logid="0419016384" type="utm" subtype="ips" eventtype="signature" level="alert" vd="root" severity="high" srcip=198.19.230.14 srccountry="United Kingdom" dstip=10.20.30.31 dstcountry="Reserved" srcintf="wan1" srcintfrole="wan" dstintf="DMZ" dstintfrole="dmz" sessionid=48178585 action="dropped" proto=6 service="HTTPS" policyid=30 policyname="WAN-to-OPAC" attack="HTTP.URI.SQL.Injection" srcport=53114 dstport=443 hostname="catalog.thornapplelibcoop.org" url="/search?q=%27%20OR%201%3D1--" direction="outgoing" attackid=15621 profile="OPAC-protect" ref="http://www.fortinet.com/ids/VID15621" incidentserialno=1402125672 msg="applications: HTTP.URI.SQL.Injection"
date=2026-02-05 time=19:36:14 devname="TLC-FW01" devid="FG100FTK23014788" eventtime=1770338174190022342 tz="-0500" logid="0419016384" type="utm" subtype="ips" eventtype="signature" level="alert" vd="root" severity="high" srcip=198.19.230.14 srccountry="United Kingdom" dstip=10.20.30.31 dstcountry="Reserved" srcintf="wan1" srcintfrole="wan" dstintf="DMZ" dstintfrole="dmz" sessionid=48179131 action="dropped" proto=6 service="HTTPS" policyid=30 policyname="WAN-to-OPAC" attack="HTTP.URI.SQL.Injection" srcport=63734 dstport=443 hostname="catalog.thornapplelibcoop.org" url="/record?id=1%20AND%20SLEEP(5)" direction="outgoing" attackid=15621 profile="OPAC-protect" ref="http://www.fortinet.com/ids/VID15621" incidentserialno=1402125697 msg="applications: HTTP.URI.SQL.Injection"
date=2026-02-05 time=19:36:16 devname="TLC-FW01" devid="FG100FTK23014788" eventtime=1770338176968880015 tz="-0500" logid="0419016384" type="utm" subtype="ips" eventtype="signature" level="alert" vd="root" severity="high" srcip=198.19.230.14 srccountry="United Kingdom" dstip=10.20.30.31 dstcountry="Reserved" srcintf="wan1" srcintfrole="wan" dstintf="DMZ" dstintfrole="dmz" sessionid=48179922 action="dropped" proto=6 service="HTTPS" policyid=30 policyname="WAN-to-OPAC" attack="HTTP.URI.SQL.Injection" srcport=64531 dstport=443 hostname="catalog.thornapplelibcoop.org" url="/record?id=1%20AND%20SLEEP(5)" direction="outgoing" attackid=15621 profile="OPAC-protect" ref="http://www.fortinet.com/ids/VID15621" incidentserialno=1402125716 msg="applications: HTTP.URI.SQL.Injection"

… (the rest is in the original file)
```

## fw01\_sslvpn\_events.log

[Open the file](inputs/fw01_sslvpn_events.log) · log, 948 KB

```
date=2026-02-05 time=06:48:09 devname="TLC-FW01" devid="FG100FTK23014788" eventtime=1770292089369934322 tz="-0500" logid="0101039424" type="event" subtype="vpn" level="information" vd="root" logdesc="SSL VPN tunnel up" action="tunnel-up" tunneltype="ssl-web" tunnelid=1184203964 remip=192.0.2.41 srccountry="United States" user="lkim" group="VPN-Staff" dst_host="N/A" reason="login successfully" msg="SSL tunnel established"
date=2026-02-05 time=06:48:11 devname="TLC-FW01" devid="FG100FTK23014788" eventtime=1770292091808372052 tz="-0500" logid="0101039947" type="event" subtype="vpn" level="information" vd="root" logdesc="SSL VPN tunnel up" action="tunnel-up" tunneltype="ssl-tunnel" tunnelid=1184203964 remip=192.0.2.41 srccountry="United States" tunnelip=10.212.134.200 user="lkim" group="VPN-Staff" dst_host="N/A" reason="tunnel established" msg="SSL tunnel established"
date=2026-02-05 time=06:58:11 devname="TLC-FW01" devid="FG100FTK23014788" eventtime=1770292691013792618 tz="-0500" logid="0101039949" type="event" subtype="vpn" level="information" vd="root" logdesc="SSL VPN statistics" action="tunnel-stats" tunneltype="ssl-tunnel" tunnelid=1184203964 remip=192.0.2.41 srccountry="United States" tunnelip=10.212.134.200 user="lkim" group="VPN-Staff" dst_host="N/A" reason="N/A" duration=600 nextstat=600 sentbyte=4442693 rcvdbyte=393736 msg="SSL tunnel statistics"
date=2026-02-05 time=07:08:11 devname="TLC-FW01" devid="FG100FTK23014788" eventtime=1770293291292975306 tz="-0500" logid="0101039949" type="event" subtype="vpn" level="information" vd="root" logdesc="SSL VPN statistics" action="tunnel-stats" tunneltype="ssl-tunnel" tunnelid=1184203964 remip=192.0.2.41 srccountry="United States" tunnelip=10.212.134.200 user="lkim" group="VPN-Staff" dst_host="N/A" reason="N/A" duration=1200 nextstat=600 sentbyte=8881386 rcvdbyte=784473 msg="SSL tunnel statistics"
date=2026-02-05 time=07:18:11 devname="TLC-FW01" devid="FG100FTK23014788" eventtime=1770293891326018313 tz="-0500" logid="0101039949" type="event" subtype="vpn" level="information" vd="root" logdesc="SSL VPN statistics" action="tunnel-stats" tunneltype="ssl-tunnel" tunnelid=1184203964 remip=192.0.2.41 srccountry="United States" tunnelip=10.212.134.200 user="lkim" group="VPN-Staff" dst_host="N/A" reason="N/A" duration=1800 nextstat=600 sentbyte=13320079 rcvdbyte=1175210 msg="SSL tunnel statistics"
date=2026-02-05 time=07:28:11 devname="TLC-FW01" devid="FG100FTK23014788" eventtime=1770294491693109451 tz="-0500" logid="0101039949" type="event" subtype="vpn" level="information" vd="root" logdesc="SSL VPN statistics" action="tunnel-stats" tunneltype="ssl-tunnel" tunnelid=1184203964 remip=192.0.2.41 srccountry="United States" tunnelip=10.212.134.200 user="lkim" group="VPN-Staff" dst_host="N/A" reason="N/A" duration=2400 nextstat=600 sentbyte=17758772 rcvdbyte=1565946 msg="SSL tunnel statistics"
date=2026-02-05 time=07:38:11 devname="TLC-FW01" devid="FG100FTK23014788" eventtime=1770295091936374693 tz="-0500" logid="0101039949" type="event" subtype="vpn" level="information" vd="root" logdesc="SSL VPN statistics" action="tunnel-stats" tunneltype="ssl-tunnel" tunnelid=1184203964 remip=192.0.2.41 srccountry="United States" tunnelip=10.212.134.200 user="lkim" group="VPN-Staff" dst_host="N/A" reason="N/A" duration=3000 nextstat=600 sentbyte=22197465 rcvdbyte=1956683 msg="SSL tunnel statistics"
date=2026-02-05 time=07:48:11 devname="TLC-FW01" devid="FG100FTK23014788" eventtime=1770295691156102684 tz="-0500" logid="0101039949" type="event" subtype="vpn" level="information" vd="root" logdesc="SSL VPN statistics" action="tunnel-stats" tunneltype="ssl-tunnel" tunnelid=1184203964 remip=192.0.2.41 srccountry="United States" tunnelip=10.212.134.200 user="lkim" group="VPN-Staff" dst_host="N/A" reason="N/A" duration=3600 nextstat=600 sentbyte=26636158 rcvdbyte=2347420 msg="SSL tunnel statistics"
date=2026-02-05 time=07:53:04 devname="TLC-FW01" devid="FG100FTK23014788" eventtime=1770295984907862651 tz="-0500" logid="0101039948" type="event" subtype="vpn" level="information" vd="root" logdesc="SSL VPN tunnel down" action="tunnel-down" tunneltype="ssl-tunnel" tunnelid=1184203964 remip=192.0.2.41 srccountry="United States" tunnelip=10.212.134.200 user="lkim" group="VPN-Staff" dst_host="N/A" reason="N/A" duration=3893 sentbyte=29960708 rcvdbyte=2668991 msg="SSL tunnel shutdown"
date=2026-02-05 time=07:53:05 devname="TLC-FW01" devid="FG100FTK23014788" eventtime=1770295985925102548 tz="-0500" logid="0101039425" type="event" subtype="vpn" level="information" vd="root" logdesc="SSL VPN tunnel down" action="tunnel-down" tunneltype="ssl-web" tunnelid=1184203964 remip=192.0.2.41 srccountry="United States" user="lkim" group="VPN-Staff" dst_host="N/A" reason="User requested termination of service" duration=3896 sentbyte=0 rcvdbyte=0 msg="SSL tunnel shutdown"
date=2026-02-05 time=18:06:20 devname="TLC-FW01" devid="FG100FTK23014788" eventtime=1770332780639050281 tz="-0500" logid="0101039424" type="event" subtype="vpn" level="information" vd="root" logdesc="SSL VPN tunnel up" action="tunnel-up" tunneltype="ssl-web" tunnelid=1184205105 remip=192.0.2.88 srccountry="United States" user="mcarlson" group="VPN-Members" dst_host="N/A" reason="login successfully" msg="SSL tunnel established"
date=2026-02-05 time=18:06:22 devname="TLC-FW01" devid="FG100FTK23014788" eventtime=1770332782205575288 tz="-0500" logid="0101039947" type="event" subtype="vpn" level="information" vd="root" logdesc="SSL VPN tunnel up" action="tunnel-up" tunneltype="ssl-tunnel" tunnelid=1184205105 remip=192.0.2.88 srccountry="United States" tunnelip=10.212.134.200 user="mcarlson" group="VPN-Members" dst_host="N/A" reason="tunnel established" msg="SSL tunnel established"
date=2026-02-05 time=18:16:22 devname="TLC-FW01" devid="FG100FTK23014788" eventtime=1770333382670346758 tz="-0500" logid="0101039949" type="event" subtype="vpn" level="information" vd="root" logdesc="SSL VPN statistics" action="tunnel-stats" tunneltype="ssl-tunnel" tunnelid=1184205105 remip=192.0.2.88 srccountry="United States" tunnelip=10.212.134.200 user="mcarlson" group="VPN-Members" dst_host="N/A" reason="N/A" duration=600 nextstat=600 sentbyte=4423854 rcvdbyte=507282 msg="SSL tunnel statistics"
date=2026-02-05 time=18:26:22 devname="TLC-FW01" devid="FG100FTK23014788" eventtime=1770333982834012108 tz="-0500" logid="0101039949" type="event" subtype="vpn" level="information" vd="root" logdesc="SSL VPN statistics" action="tunnel-stats" tunneltype="ssl-tunnel" tunnelid=1184205105 remip=192.0.2.88 srccountry="United States" tunnelip=10.212.134.200 user="mcarlson" group="VPN-Members" dst_host="N/A" reason="N/A" duration=1200 nextstat=600 sentbyte=8843709 rcvdbyte=1011565 msg="SSL tunnel statistics"
date=2026-02-05 time=18:36:22 devname="TLC-FW01" devid="FG100FTK23014788" eventtime=1770334582532385351 tz="-0500" logid="0101039949" type="event" subtype="vpn" level="information" vd="root" logdesc="SSL VPN statistics" action="tunnel-stats" tunneltype="ssl-tunnel" tunnelid=1184205105 remip=192.0.2.88 srccountry="United States" tunnelip=10.212.134.200 user="mcarlson" group="VPN-Members" dst_host="N/A" reason="N/A" duration=1800 nextstat=600 sentbyte=13263564 rcvdbyte=1515847 msg="SSL tunnel statistics"
date=2026-02-05 time=18:46:22 devname="TLC-FW01" devid="FG100FTK23014788" eventtime=1770335182025696630 tz="-0500" logid="0101039949" type="event" subtype="vpn" level="information" vd="root" logdesc="SSL VPN statistics" action="tunnel-stats" tunneltype="ssl-tunnel" tunnelid=1184205105 remip=192.0.2.88 srccountry="United States" tunnelip=10.212.134.200 user="mcarlson" group="VPN-Members" dst_host="N/A" reason="N/A" duration=2400 nextstat=600 sentbyte=17683419 rcvdbyte=2020130 msg="SSL tunnel statistics"
date=2026-02-05 time=18:56:22 devname="TLC-FW01" devid="FG100FTK23014788" eventtime=1770335782001584238 tz="-0500" logid="0101039949" type="event" subtype="vpn" level="information" vd="root" logdesc="SSL VPN statistics" action="tunnel-stats" tunneltype="ssl-tunnel" tunnelid=1184205105 remip=192.0.2.88 srccountry="United States" tunnelip=10.212.134.200 user="mcarlson" group="VPN-Members" dst_host="N/A" reason="N/A" duration=3000 nextstat=600 sentbyte=22103274 rcvdbyte=2524413 msg="SSL tunnel statistics"
date=2026-02-05 time=19:06:22 devname="TLC-FW01" devid="FG100FTK23014788" eventtime=1770336382991877372 tz="-0500" logid="0101039949" type="event" subtype="vpn" level="information" vd="root" logdesc="SSL VPN statistics" action="tunnel-stats" tunneltype="ssl-tunnel" tunnelid=1184205105 remip=192.0.2.88 srccountry="United States" tunnelip=10.212.134.200 user="mcarlson" group="VPN-Members" dst_host="N/A" reason="N/A" duration=3600 nextstat=600 sentbyte=26523129 rcvdbyte=3028695 msg="SSL tunnel statistics"
date=2026-02-05 time=19:09:08 devname="TLC-FW01" devid="FG100FTK23014788" eventtime=1770336548980342948 tz="-0500" logid="0101039948" type="event" subtype="vpn" level="information" vd="root" logdesc="SSL VPN tunnel down" action="tunnel-down" tunneltype="ssl-tunnel" tunnelid=1184205105 remip=192.0.2.88 srccountry="United States" tunnelip=10.212.134.200 user="mcarlson" group="VPN-Members" dst_host="N/A" reason="User requested termination of service" duration=3766 sentbyte=28860634 rcvdbyte=3330474 msg="SSL tunnel shutdown"
date=2026-02-05 time=19:09:09 devname="TLC-FW01" devid="FG100FTK23014788" eventtime=1770336549924815045 tz="-0500" logid="0101039425" type="event" subtype="vpn" level="information" vd="root" logdesc="SSL VPN tunnel down" action="tunnel-down" tunneltype="ssl-web" tunnelid=1184205105 remip=192.0.2.88 srccountry="United States" user="mcarlson" group="VPN-Members" dst_host="N/A" reason="User requested termination of service" duration=3769 sentbyte=0 rcvdbyte=0 msg="SSL tunnel shutdown"
date=2026-02-05 time=19:10:38 devname="TLC-FW01" devid="FG100FTK23014788" eventtime=1770336638906282387 tz="-0500" logid="0101039424" type="event" subtype="vpn" level="information" vd="root" logdesc="SSL VPN tunnel up" action="tunnel-up" tunneltype="ssl-web" tunnelid=1184204280 remip=192.0.2.203 srccountry="United States" user="khernandez" group="VPN-Staff" dst_host="N/A" reason="login successfully" msg="SSL tunnel established"
date=2026-02-05 time=19:10:40 devname="TLC-FW01" devid="FG100FTK23014788" eventtime=1770336640570346464 tz="-0500" logid="0101039947" type="event" subtype="vpn" level="information" vd="root" logdesc="SSL VPN tunnel up" action="tunnel-up" tunneltype="ssl-tunnel" tunnelid=1184204280 remip=192.0.2.203 srccountry="United States" tunnelip=10.212.134.201 user="khernandez" group="VPN-Staff" dst_host="N/A" reason="tunnel established" msg="SSL tunnel established"
date=2026-02-05 time=19:20:40 devname="TLC-FW01" devid="FG100FTK23014788" eventtime=1770337240708717971 tz="-0500" logid="0101039949" type="event" subtype="vpn" level="information" vd="root" logdesc="SSL VPN statistics" action="tunnel-stats" tunneltype="ssl-tunnel" tunnelid=1184204280 remip=192.0.2.203 srccountry="United States" tunnelip=10.212.134.201 user="khernandez" group="VPN-Staff" dst_host="N/A" reason="N/A" duration=600 nextstat=600 sentbyte=4319331 rcvdbyte=455439 msg="SSL tunnel statistics"
date=2026-02-05 time=19:30:40 devname="TLC-FW01" devid="FG100FTK23014788" eventtime=1770337840778028886 tz="-0500" logid="0101039949" type="event" subtype="vpn" level="information" vd="root" logdesc="SSL VPN statistics" action="tunnel-stats" tunneltype="ssl-tunnel" tunnelid=1184204280 remip=192.0.2.203 srccountry="United States" tunnelip=10.212.134.201 user="khernandez" group="VPN-Staff" dst_host="N/A" reason="N/A" duration=1200 nextstat=600 sentbyte=8634663 rcvdbyte=907878 msg="SSL tunnel statistics"

… (the rest is in the original file)
```

## fw01\_traffic\_vpnpool\_rds01.log

[Open the file](inputs/fw01_traffic_vpnpool_rds01.log) · log, 327 KB

```
date=2026-02-05 time=00:32:00 devname="TLC-FW01" devid="FG100FTK23014788" eventtime=1770269520251497548 tz="-0500" logid="0000000013" type="traffic" subtype="forward" level="notice" vd="root" srcip=10.20.10.15 srcport=51493 srcintf="SRV" srcintfrole="lan" dstip=192.0.2.10 dstport=443 dstintf="wan1" dstintfrole="wan" srccountry="Reserved" dstcountry="United States" sessionid=48121491 proto=6 action="close" policyid=41 policytype="policy" policyname="RDS-to-Internet" service="HTTPS" trandisp="snat" duration=28 sentbyte=9546 rcvdbyte=29832 sentpkt=45 rcvdpkt=27 appcat="unscanned"
date=2026-02-05 time=06:44:00 devname="TLC-FW01" devid="FG100FTK23014788" eventtime=1770291840159391526 tz="-0500" logid="0000000013" type="traffic" subtype="forward" level="notice" vd="root" srcip=10.20.10.15 srcport=54596 srcintf="SRV" srcintfrole="lan" dstip=192.0.2.10 dstport=443 dstintf="wan1" dstintfrole="wan" srccountry="Reserved" dstcountry="United States" sessionid=48122644 proto=6 action="close" policyid=41 policytype="policy" policyname="RDS-to-Internet" service="HTTPS" trandisp="snat" duration=14 sentbyte=12859 rcvdbyte=26149 sentpkt=61 rcvdpkt=23 appcat="unscanned"
date=2026-02-05 time=06:58:35 devname="TLC-FW01" devid="FG100FTK23014788" eventtime=1770292715375396933 tz="-0500" logid="0000000013" type="traffic" subtype="forward" level="notice" vd="root" srcip=10.212.134.200 srcport=60911 srcintf="ssl.root" srcintfrole="undefined" dstip=10.20.10.10 dstport=53 dstintf="SRV" dstintfrole="lan" srccountry="Reserved" dstcountry="Reserved" sessionid=48127163 proto=17 action="accept" policyid=20 policytype="policy" policyname="SSLVPN-Staff" user="lkim" group="VPN-Staff" authserver="TLC-AD" service="DNS" trandisp="noop" duration=180 sentbyte=85 rcvdbyte=276 sentpkt=1 rcvdpkt=1 appcat="unscanned"
date=2026-02-05 time=07:05:00 devname="TLC-FW01" devid="FG100FTK23014788" eventtime=1770293100692652161 tz="-0500" logid="0000000013" type="traffic" subtype="forward" level="notice" vd="root" srcip=10.212.134.200 srcport=62638 srcintf="ssl.root" srcintfrole="undefined" dstip=10.20.10.10 dstport=53 dstintf="SRV" dstintfrole="lan" srccountry="Reserved" dstcountry="Reserved" sessionid=48128493 proto=17 action="accept" policyid=20 policytype="policy" policyname="SSLVPN-Staff" user="lkim" group="VPN-Staff" authserver="TLC-AD" service="DNS" trandisp="noop" duration=180 sentbyte=84 rcvdbyte=251 sentpkt=1 rcvdpkt=1 appcat="unscanned"
date=2026-02-05 time=07:12:09 devname="TLC-FW01" devid="FG100FTK23014788" eventtime=1770293529442091035 tz="-0500" logid="0000000013" type="traffic" subtype="forward" level="notice" vd="root" srcip=10.20.10.15 srcport=58026 srcintf="SRV" srcintfrole="lan" dstip=10.20.20.21 dstport=8443 dstintf="ILS" dstintfrole="lan" srccountry="Reserved" dstcountry="Reserved" sessionid=48130251 proto=6 action="close" policyid=40 policytype="policy" policyname="RDS-to-ILS" service="tcp/8443" trandisp="noop" duration=234 sentbyte=185361 rcvdbyte=118547 sentpkt=882 rcvdpkt=108 appcat="unscanned"
date=2026-02-05 time=07:32:11 devname="TLC-FW01" devid="FG100FTK23014788" eventtime=1770294731395361509 tz="-0500" logid="0000000013" type="traffic" subtype="forward" level="notice" vd="root" srcip=10.212.134.200 srcport=54665 srcintf="ssl.root" srcintfrole="undefined" dstip=10.20.10.12 dstport=445 dstintf="SRV" dstintfrole="lan" srccountry="Reserved" dstcountry="Reserved" sessionid=48124829 proto=6 action="close" policyid=20 policytype="policy" policyname="SSLVPN-Staff" user="lkim" group="VPN-Staff" authserver="TLC-AD" service="SMB" trandisp="noop" duration=2594 sentbyte=364614 rcvdbyte=2797160 sentpkt=1736 rcvdpkt=2566 appcat="unscanned"
date=2026-02-05 time=07:32:54 devname="TLC-FW01" devid="FG100FTK23014788" eventtime=1770294774450474746 tz="-0500" logid="0000000013" type="traffic" subtype="forward" level="notice" vd="root" srcip=10.20.10.15 srcport=50394 srcintf="SRV" srcintfrole="lan" dstip=10.20.20.21 dstport=8443 dstintf="ILS" dstintfrole="lan" srccountry="Reserved" dstcountry="Reserved" sessionid=48131217 proto=6 action="close" policyid=40 policytype="policy" policyname="RDS-to-ILS" service="tcp/8443" trandisp="noop" duration=843 sentbyte=37451 rcvdbyte=1900579 sentpkt=178 rcvdpkt=1743 appcat="unscanned"
date=2026-02-05 time=07:52:40 devname="TLC-FW01" devid="FG100FTK23014788" eventtime=1770295960309392161 tz="-0500" logid="0000000013" type="traffic" subtype="forward" level="notice" vd="root" srcip=10.212.134.200 srcport=56090 srcintf="ssl.root" srcintfrole="undefined" dstip=10.20.10.15 dstport=3389 dstintf="SRV" dstintfrole="lan" srccountry="Reserved" dstcountry="Reserved" sessionid=48126934 proto=6 action="close" policyid=20 policytype="policy" policyname="SSLVPN-Staff" user="lkim" group="VPN-Staff" authserver="TLC-AD" service="RDP" trandisp="noop" duration=3736 sentbyte=2170616 rcvdbyte=26002560 sentpkt=10336 rcvdpkt=23855 appcat="unscanned"
date=2026-02-05 time=08:38:29 devname="TLC-FW01" devid="FG100FTK23014788" eventtime=1770298709854249012 tz="-0500" logid="0000000013" type="traffic" subtype="forward" level="notice" vd="root" srcip=10.20.10.15 srcport=57430 srcintf="SRV" srcintfrole="lan" dstip=10.20.20.21 dstport=8443 dstintf="ILS" dstintfrole="lan" srccountry="Reserved" dstcountry="Reserved" sessionid=48133693 proto=6 action="close" policyid=40 policytype="policy" policyname="RDS-to-ILS" service="tcp/8443" trandisp="noop" duration=373 sentbyte=82089 rcvdbyte=394432 sentpkt=390 rcvdpkt=361 appcat="unscanned"
date=2026-02-05 time=08:51:14 devname="TLC-FW01" devid="FG100FTK23014788" eventtime=1770299474428892709 tz="-0500" logid="0000000013" type="traffic" subtype="forward" level="notice" vd="root" srcip=10.20.10.15 srcport=56235 srcintf="SRV" srcintfrole="lan" dstip=10.20.20.21 dstport=8443 dstintf="ILS" dstintfrole="lan" srccountry="Reserved" dstcountry="Reserved" sessionid=48133816 proto=6 action="close" policyid=40 policytype="policy" policyname="RDS-to-ILS" service="tcp/8443" trandisp="noop" duration=409 sentbyte=209941 rcvdbyte=1428402 sentpkt=999 rcvdpkt=1310 appcat="unscanned"
date=2026-02-05 time=09:03:59 devname="TLC-FW01" devid="FG100FTK23014788" eventtime=1770300239019797665 tz="-0500" logid="0000000013" type="traffic" subtype="forward" level="notice" vd="root" srcip=10.20.10.15 srcport=61161 srcintf="SRV" srcintfrole="lan" dstip=10.20.20.21 dstport=8443 dstintf="ILS" dstintfrole="lan" srccountry="Reserved" dstcountry="Reserved" sessionid=48134154 proto=6 action="close" policyid=40 policytype="policy" policyname="RDS-to-ILS" service="tcp/8443" trandisp="noop" duration=318 sentbyte=53401 rcvdbyte=444463 sentpkt=254 rcvdpkt=407 appcat="unscanned"
date=2026-02-05 time=09:15:02 devname="TLC-FW01" devid="FG100FTK23014788" eventtime=1770300902023503327 tz="-0500" logid="0000000013" type="traffic" subtype="forward" level="notice" vd="root" srcip=10.20.10.15 srcport=50260 srcintf="SRV" srcintfrole="lan" dstip=10.20.20.21 dstport=8443 dstintf="ILS" dstintfrole="lan" srccountry="Reserved" dstcountry="Reserved" sessionid=48135155 proto=6 action="close" policyid=40 policytype="policy" policyname="RDS-to-ILS" service="tcp/8443" trandisp="noop" duration=440 sentbyte=232493 rcvdbyte=507459 sentpkt=1107 rcvdpkt=465 appcat="unscanned"
date=2026-02-05 time=09:27:03 devname="TLC-FW01" devid="FG100FTK23014788" eventtime=1770301623977032933 tz="-0500" logid="0000000013" type="traffic" subtype="forward" level="notice" vd="root" srcip=10.20.10.15 srcport=53592 srcintf="SRV" srcintfrole="lan" dstip=10.20.20.21 dstport=8443 dstintf="ILS" dstintfrole="lan" srccountry="Reserved" dstcountry="Reserved" sessionid=48137029 proto=6 action="close" policyid=40 policytype="policy" policyname="RDS-to-ILS" service="tcp/8443" trandisp="noop" duration=587 sentbyte=162201 rcvdbyte=1168332 sentpkt=772 rcvdpkt=1071 appcat="unscanned"
date=2026-02-05 time=09:45:02 devname="TLC-FW01" devid="FG100FTK23014788" eventtime=1770302702131057269 tz="-0500" logid="0000000013" type="traffic" subtype="forward" level="notice" vd="root" srcip=10.20.10.15 srcport=63947 srcintf="SRV" srcintfrole="lan" dstip=10.20.20.21 dstport=8443 dstintf="ILS" dstintfrole="lan" srccountry="Reserved" dstcountry="Reserved" sessionid=48138251 proto=6 action="close" policyid=40 policytype="policy" policyname="RDS-to-ILS" service="tcp/8443" trandisp="noop" duration=707 sentbyte=91665 rcvdbyte=1399567 sentpkt=436 rcvdpkt=1284 appcat="unscanned"
date=2026-02-05 time=10:22:45 devname="TLC-FW01" devid="FG100FTK23014788" eventtime=1770304965306173830 tz="-0500" logid="0000000013" type="traffic" subtype="forward" level="notice" vd="root" srcip=10.20.10.15 srcport=55814 srcintf="SRV" srcintfrole="lan" dstip=10.20.20.21 dstport=8443 dstintf="ILS" dstintfrole="lan" srccountry="Reserved" dstcountry="Reserved" sessionid=48139631 proto=6 action="close" policyid=40 policytype="policy" policyname="RDS-to-ILS" service="tcp/8443" trandisp="noop" duration=876 sentbyte=272279 rcvdbyte=2475737 sentpkt=1296 rcvdpkt=2271 appcat="unscanned"
date=2026-02-05 time=10:33:45 devname="TLC-FW01" devid="FG100FTK23014788" eventtime=1770305625700259372 tz="-0500" logid="0000000013" type="traffic" subtype="forward" level="notice" vd="root" srcip=10.20.10.15 srcport=61216 srcintf="SRV" srcintfrole="lan" dstip=10.20.20.21 dstport=8443 dstintf="ILS" dstintfrole="lan" srccountry="Reserved" dstcountry="Reserved" sessionid=48140510 proto=6 action="close" policyid=40 policytype="policy" policyname="RDS-to-ILS" service="tcp/8443" trandisp="noop" duration=438 sentbyte=275771 rcvdbyte=132514 sentpkt=1313 rcvdpkt=121 appcat="unscanned"
date=2026-02-05 time=11:25:33 devname="TLC-FW01" devid="FG100FTK23014788" eventtime=1770308733328935226 tz="-0500" logid="0000000013" type="traffic" subtype="forward" level="notice" vd="root" srcip=10.20.10.15 srcport=64296 srcintf="SRV" srcintfrole="lan" dstip=10.20.20.21 dstport=8443 dstintf="ILS" dstintfrole="lan" srccountry="Reserved" dstcountry="Reserved" sessionid=48141087 proto=6 action="close" policyid=40 policytype="policy" policyname="RDS-to-ILS" service="tcp/8443" trandisp="noop" duration=579 sentbyte=231893 rcvdbyte=1938201 sentpkt=1104 rcvdpkt=1778 appcat="unscanned"
date=2026-02-05 time=12:00:53 devname="TLC-FW01" devid="FG100FTK23014788" eventtime=1770310853149319866 tz="-0500" logid="0000000013" type="traffic" subtype="forward" level="notice" vd="root" srcip=10.20.10.15 srcport=51796 srcintf="SRV" srcintfrole="lan" dstip=10.20.20.21 dstport=8443 dstintf="ILS" dstintfrole="lan" srccountry="Reserved" dstcountry="Reserved" sessionid=48141538 proto=6 action="close" policyid=40 policytype="policy" policyname="RDS-to-ILS" service="tcp/8443" trandisp="noop" duration=212 sentbyte=52909 rcvdbyte=1407942 sentpkt=251 rcvdpkt=1291 appcat="unscanned"
date=2026-02-05 time=12:49:00 devname="TLC-FW01" devid="FG100FTK23014788" eventtime=1770313740710871524 tz="-0500" logid="0000000013" type="traffic" subtype="forward" level="notice" vd="root" srcip=10.20.10.15 srcport=52899 srcintf="SRV" srcintfrole="lan" dstip=192.0.2.10 dstport=443 dstintf="wan1" dstintfrole="wan" srccountry="Reserved" dstcountry="United States" sessionid=48148622 proto=6 action="close" policyid=41 policytype="policy" policyname="RDS-to-Internet" service="HTTPS" trandisp="snat" duration=15 sentbyte=7484 rcvdbyte=10138 sentpkt=35 rcvdpkt=9 appcat="unscanned"
date=2026-02-05 time=12:59:36 devname="TLC-FW01" devid="FG100FTK23014788" eventtime=1770314376403472823 tz="-0500" logid="0000000013" type="traffic" subtype="forward" level="notice" vd="root" srcip=10.20.10.15 srcport=60688 srcintf="SRV" srcintfrole="lan" dstip=10.20.20.21 dstport=8443 dstintf="ILS" dstintfrole="lan" srccountry="Reserved" dstcountry="Reserved" sessionid=48151022 proto=6 action="close" policyid=40 policytype="policy" policyname="RDS-to-ILS" service="tcp/8443" trandisp="noop" duration=577 sentbyte=39438 rcvdbyte=1729805 sentpkt=187 rcvdpkt=1586 appcat="unscanned"

… (the rest is in the original file)
```

## opac01\_access\_filtered.log

[Open the file](inputs/opac01_access_filtered.log) · log, 88 KB

```
203.0.113.136 - - [05/Feb/2026:07:05:03 -0500] "GET /covers/9783990241289.jpg HTTP/1.1" 404 196 "https://catalog.thornapplelibcoop.org/search" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36"
203.0.113.143 - - [05/Feb/2026:07:35:32 -0500] "GET /covers/9787965437187.jpg HTTP/1.1" 404 196 "https://catalog.thornapplelibcoop.org/search" "Mozilla/5.0 (iPhone; CPU iPhone OS 18_2 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.2 Mobile/15E148 Safari/604.1"
203.0.113.126 - - [05/Feb/2026:07:38:21 -0500] "GET /covers/9788164329598.jpg HTTP/1.1" 404 196 "https://catalog.thornapplelibcoop.org/search" "Mozilla/5.0 (iPhone; CPU iPhone OS 18_2 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.2 Mobile/15E148 Safari/604.1"
198.19.230.14 - - [05/Feb/2026:07:46:29 -0500] "GET / HTTP/1.1" 200 8812 "-" "Mozilla/5.0 zgrab/0.x"
203.0.113.86 - - [05/Feb/2026:07:49:03 -0500] "GET /covers/9788614109346.jpg HTTP/1.1" 404 196 "https://catalog.thornapplelibcoop.org/search" "Mozilla/5.0 (iPhone; CPU iPhone OS 18_2 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.2 Mobile/15E148 Safari/604.1"
192.0.2.118 - - [05/Feb/2026:08:08:15 -0500] "GET /account/login HTTP/1.1" 401 412 "-" "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Safari/605.1.15"
192.0.2.155 - - [05/Feb/2026:08:12:29 -0500] "GET /apple-touch-icon-precomposed.png HTTP/1.1" 404 196 "-" "Mozilla/5.0 (iPhone; CPU iPhone OS 18_2 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.2 Mobile/15E148 Safari/604.1"
203.0.113.226 - - [05/Feb/2026:08:15:13 -0500] "GET /favicon.ico HTTP/1.1" 404 196 "-" "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Safari/605.1.15"
203.0.113.134 - - [05/Feb/2026:08:23:32 -0500] "GET /apple-touch-icon-precomposed.png HTTP/1.1" 404 196 "-" "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Safari/605.1.15"
192.0.2.158 - - [05/Feb/2026:08:30:47 -0500] "GET /favicon.ico HTTP/1.1" 404 196 "-" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36"
203.0.113.156 - - [05/Feb/2026:08:30:58 -0500] "GET /covers/9782933245054.jpg HTTP/1.1" 404 196 "https://catalog.thornapplelibcoop.org/search" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36"
203.0.113.86 - - [05/Feb/2026:09:12:37 -0500] "GET /account/login HTTP/1.1" 401 412 "-" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36"
192.0.2.80 - - [05/Feb/2026:09:16:52 -0500] "GET /apple-touch-icon-precomposed.png HTTP/1.1" 404 196 "-" "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Safari/605.1.15"
203.0.113.224 - - [05/Feb/2026:09:37:29 -0500] "GET /covers/9789460131521.jpg HTTP/1.1" 404 196 "https://catalog.thornapplelibcoop.org/search" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36"
203.0.113.182 - - [05/Feb/2026:10:04:55 -0500] "GET /covers/9781527825890.jpg HTTP/1.1" 404 196 "https://catalog.thornapplelibcoop.org/search" "Mozilla/5.0 (iPhone; CPU iPhone OS 18_2 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.2 Mobile/15E148 Safari/604.1"
203.0.113.86 - - [05/Feb/2026:10:35:21 -0500] "GET /covers/9782931915538.jpg HTTP/1.1" 404 196 "https://catalog.thornapplelibcoop.org/search" "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Safari/605.1.15"
192.0.2.121 - - [05/Feb/2026:10:52:26 -0500] "GET /record/b1882791 HTTP/1.1" 404 196 "-" "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Safari/605.1.15"
192.0.2.223 - - [05/Feb/2026:10:53:06 -0500] "GET /favicon.ico HTTP/1.1" 404 196 "-" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36"
203.0.113.107 - - [05/Feb/2026:10:59:55 -0500] "GET /record/b1819392 HTTP/1.1" 404 196 "-" "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Safari/605.1.15"
203.0.113.86 - - [05/Feb/2026:12:11:26 -0500] "GET /covers/9786829870362.jpg HTTP/1.1" 404 196 "https://catalog.thornapplelibcoop.org/search" "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Safari/605.1.15"
203.0.113.190 - - [05/Feb/2026:12:18:31 -0500] "GET /covers/9782356798010.jpg HTTP/1.1" 404 196 "https://catalog.thornapplelibcoop.org/search" "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Safari/605.1.15"
203.0.113.237 - - [05/Feb/2026:12:24:03 -0500] "GET /record/b1432987 HTTP/1.1" 404 196 "-" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36"
203.0.113.182 - - [05/Feb/2026:12:24:22 -0500] "GET /covers/9785978208856.jpg HTTP/1.1" 404 196 "https://catalog.thornapplelibcoop.org/search" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36"
198.18.177.3 - - [05/Feb/2026:12:43:25 -0500] "GET / HTTP/1.1" 200 8812 "-" "Mozilla/5.0 zgrab/0.x"
203.0.113.163 - - [05/Feb/2026:12:47:26 -0500] "GET /covers/9787282986672.jpg HTTP/1.1" 404 196 "https://catalog.thornapplelibcoop.org/search" "Mozilla/5.0 (iPhone; CPU iPhone OS 18_2 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.2 Mobile/15E148 Safari/604.1"
203.0.113.122 - - [05/Feb/2026:12:59:19 -0500] "GET /covers/9785352274382.jpg HTTP/1.1" 404 196 "https://catalog.thornapplelibcoop.org/search" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36"
192.0.2.126 - - [05/Feb/2026:13:00:15 -0500] "GET /favicon.ico HTTP/1.1" 404 196 "-" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36"
192.0.2.155 - - [05/Feb/2026:13:17:24 -0500] "GET /covers/9785428828939.jpg HTTP/1.1" 404 196 "https://catalog.thornapplelibcoop.org/search" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36"
192.0.2.97 - - [05/Feb/2026:13:33:09 -0500] "GET /record/b1277823 HTTP/1.1" 404 196 "-" "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Safari/605.1.15"
192.0.2.162 - - [05/Feb/2026:13:36:57 -0500] "GET /apple-touch-icon-precomposed.png HTTP/1.1" 404 196 "-" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36"
192.0.2.78 - - [05/Feb/2026:13:57:36 -0500] "GET /favicon.ico HTTP/1.1" 404 196 "-" "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Safari/605.1.15"
203.0.113.236 - - [05/Feb/2026:14:24:15 -0500] "GET /covers/9787842856267.jpg HTTP/1.1" 404 196 "https://catalog.thornapplelibcoop.org/search" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36"
192.0.2.144 - - [05/Feb/2026:14:38:27 -0500] "GET /account/login HTTP/1.1" 401 412 "-" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36"
192.0.2.29 - - [05/Feb/2026:15:12:20 -0500] "GET /account/login HTTP/1.1" 401 412 "-" "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Safari/605.1.15"
192.0.2.83 - - [05/Feb/2026:15:31:30 -0500] "GET /apple-touch-icon-precomposed.png HTTP/1.1" 404 196 "-" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36"
203.0.113.92 - - [05/Feb/2026:15:57:48 -0500] "GET /covers/9781667033001.jpg HTTP/1.1" 404 196 "https://catalog.thornapplelibcoop.org/search" "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Safari/605.1.15"
192.0.2.28 - - [05/Feb/2026:16:01:53 -0500] "GET /covers/9784502203923.jpg HTTP/1.1" 404 196 "https://catalog.thornapplelibcoop.org/search" "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Safari/605.1.15"
192.0.2.29 - - [05/Feb/2026:16:13:28 -0500] "GET /covers/9784943861697.jpg HTTP/1.1" 404 196 "https://catalog.thornapplelibcoop.org/search" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36"
192.0.2.201 - - [05/Feb/2026:16:22:26 -0500] "GET /account/login HTTP/1.1" 401 412 "-" "Mozilla/5.0 (iPhone; CPU iPhone OS 18_2 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.2 Mobile/15E148 Safari/604.1"
192.0.2.58 - - [05/Feb/2026:16:57:53 -0500] "GET /apple-touch-icon-precomposed.png HTTP/1.1" 404 196 "-" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36"
203.0.113.103 - - [05/Feb/2026:16:59:52 -0500] "GET /covers/9781948730602.jpg HTTP/1.1" 404 196 "https://catalog.thornapplelibcoop.org/search" "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Safari/605.1.15"
203.0.113.163 - - [05/Feb/2026:17:17:10 -0500] "GET /covers/9789194036398.jpg HTTP/1.1" 404 196 "https://catalog.thornapplelibcoop.org/search" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36"
192.0.2.244 - - [05/Feb/2026:17:36:03 -0500] "GET /covers/9782410058557.jpg HTTP/1.1" 404 196 "https://catalog.thornapplelibcoop.org/search" "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Safari/605.1.15"
192.0.2.34 - - [05/Feb/2026:17:41:45 -0500] "GET /apple-touch-icon-precomposed.png HTTP/1.1" 404 196 "-" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36"
203.0.113.179 - - [05/Feb/2026:18:02:11 -0500] "GET /covers/9786972313331.jpg HTTP/1.1" 404 196 "https://catalog.thornapplelibcoop.org/search" "Mozilla/5.0 (iPhone; CPU iPhone OS 18_2 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.2 Mobile/15E148 Safari/604.1"
203.0.113.108 - - [05/Feb/2026:18:07:27 -0500] "GET /apple-touch-icon-precomposed.png HTTP/1.1" 404 196 "-" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36"
203.0.113.87 - - [05/Feb/2026:18:09:42 -0500] "GET /apple-touch-icon-precomposed.png HTTP/1.1" 404 196 "-" "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Safari/605.1.15"
203.0.113.134 - - [05/Feb/2026:19:06:45 -0500] "GET /record/b1056329 HTTP/1.1" 404 196 "-" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36"
192.0.2.80 - - [05/Feb/2026:19:17:05 -0500] "GET /covers/9788125803516.jpg HTTP/1.1" 404 196 "https://catalog.thornapplelibcoop.org/search" "Mozilla/5.0 (iPhone; CPU iPhone OS 18_2 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.2 Mobile/15E148 Safari/604.1"
198.19.230.14 - - [05/Feb/2026:19:35:55 -0500] "GET / HTTP/1.1" 200 8812 "-" "curl/8.5.0"
198.19.230.14 - - [05/Feb/2026:19:35:56 -0500] "GET /.git/config HTTP/1.1" 404 196 "-" "curl/8.5.0"
192.0.2.244 - - [05/Feb/2026:19:46:32 -0500] "GET /covers/9786749957437.jpg HTTP/1.1" 404 196 "https://catalog.thornapplelibcoop.org/search" "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Safari/605.1.15"

… (the rest is in the original file)
```

## vpn\_accounts\_hosts\_share.xlsx

[Open the file](inputs/vpn_accounts_hosts_share.xlsx) · Excel workbook, 15 KB

**Sheet: VPN accounts**

| SSL VPN accounts on TLC-FW01, as of 2026-02-10. Sign-in is checked against Active Directory; only members of the three VPN groups are looked up. |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Account | Name | Position | Firewall group | FortiToken | Usual remote address | Notes |
| rcunningham | Ronald Cunningham | Director, TLC | VPN-Staff | On | 203.0.113.64 |   |
| swashington | Selam Washington | Systems Manager, TLC | VPN-Staff | On | 192.0.2.17 | Domain administrator |
| dfriedman | Donna Friedman | ILS Coordinator, TLC | VPN-Staff | On | 203.0.113.77 |   |
| khernandez | Kyle Hernandez | Network Support Specialist, TLC | VPN-Staff | On | 192.0.2.203 |   |
| iherrera | Ingrid Herrera | Cataloging Specialist, TLC | VPN-Staff | On | 192.0.2.119 | Works from home mornings, Mon/Tue/Fri |
| lkim | Latoya Kim | Delivery and Member Services, TLC | VPN-Staff | On | 192.0.2.41 |   |
| tjohnston | Tuan Johnston | Business Manager, TLC | VPN-Staff | On | 203.0.113.91 |   |
| awhitfield | Amy Whitfield | Director, Alder Creek District Library | VPN-Members | On | 192.0.2.150 |   |
| mcarlson | Mei Carlson | Circulation Supervisor, Alder Creek District Library | VPN-Members | Off | 192.0.2.88 | Token removed 2026-01-22, phone replaced (ticket 26-0061). New token not assigned. Account disabled 2026-02-10. |
| hollis-circ | Shared desk account | Hollis Township Library, circulation desk | VPN-Members | Off | 203.0.113.187 | Exempt from token since 2024-03, desk has no cell phone. Fixed address, library guest line. |
| lectern-support | Lectern Library Systems, support | ILS vendor | VPN-Vendor | On | 192.0.2.230 | Maintenance window second Sunday of the month, 01:00-03:30 |

**Sheet: Hosts and networks**

| Servers and address ranges |   |   |   |   |
|---|---|---|---|---|
| Name | Inside address | Public address | System | Role / notes |
| TLC-FW01 | 10.20.0.1 (SRV side 10.20.10.1) | 203.0.113.10 | FortiGate 100F, FortiOS 7.4 | SSL VPN gateway and all routing between the networks below |
| TLC-DC01 | 10.20.10.10 |   | Windows Server 2022 | Domain controller, DNS |
| TLC-FS01 | 10.20.10.12 |   | Windows Server 2022 | File server. Share "Members": one folder per library plus Common |
| TLC-RDS01 | 10.20.10.15 |   | Windows Server 2022 | Remote desktop host with the Lectern ILS client. ILS has its own sign-in, separate from Windows |
| TLC-ILS01 | 10.20.20.21 |   | Linux | Lectern ILS application server (tcp/8443) |
| TLC-ILSDB01 | 10.20.20.22 |   | Linux | ILS database: patron, item and loan records for all member libraries |
| TLC-OPAC01 | 10.20.30.31 | 203.0.113.11 | Linux, Apache | Public catalog, catalog.thornapplelibcoop.org |
| TLC-BK01 | 10.20.40.18 |   | NAS | Backup storage. Runs nightly job as svc-backup, 22:00 |
| SRV network | 10.20.10.0/24 |   |   |   |
| ILS network | 10.20.20.0/24 |   |   |   |
| DMZ | 10.20.30.0/24 |   |   |   |
| BKP network | 10.20.40.0/24 |   |   |   |
| TLC office PCs | 10.20.5.0/24 |   |   |   |
| SSL VPN address pool | 10.212.134.200 - 10.212.134.220 |   |   | Addresses are reused as tunnels close |
| Member library networks | 10.31.x.0/24 |   |   | Site-to-site tunnels. 2 Bowen Prairie, 3 Cutler Lake, 4 Alder Creek, 5 Marl Lake, 6 Pine Ridge, 7 Hollis Township, 8 Sable Run |
| TLC public block | 203.0.113.8/29 |   |   | Ours |
| Remote monitoring agent | 192.0.2.10 |   |   | Check-in address for the agent on TLC-RDS01 |

**Sheet: Firewall policies**

| Policies on TLC-FW01 that apply to the exports |   |   |   |   |   |
|---|---|---|---|---|---|
| Policy ID | Name | From | To | Services | Action |
| 20 | SSLVPN-Staff | VPN-Staff | TLC-DC01, TLC-FS01, TLC-RDS01 | DNS, SMB, RDP | Accept |
| 21 | SSLVPN-Members | VPN-Members | TLC-DC01 | DNS | Accept |
| 21 | SSLVPN-Members | VPN-Members | TLC-FS01 | SMB | Accept |
| 21 | SSLVPN-Members | VPN-Members | TLC-RDS01 | RDP | Accept |
| 22 | SSLVPN-Vendor | VPN-Vendor | TLC-ILS01, TLC-ILSDB01 | SSH, tcp/8443 | Accept |
| 30 | WAN-to-OPAC | Internet | TLC-OPAC01 | HTTPS, with IPS profile OPAC-protect | Accept |
| 40 | RDS-to-ILS | TLC-RDS01 | TLC-ILS01 | tcp/8443 | Accept |
| 41 | RDS-to-Internet | TLC-RDS01 | Internet | HTTP, HTTPS | Accept |
| 0 | Implicit deny | Any | Any | Any | Deny, logged |

**Sheet: Members share listing**

| \\\\TLC-FS01\\Members: the two folders mcarlson can open (AlderCreek, Common). Listed by Donna Friedman 2026-02-10. Record counts exclude the header row. |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Path under Members | Size (bytes) | Modified | Contents | Personal data held | Records | Personal data fields |
| AlderCreek\\Board\\Board\_Packet\_2025-09.pdf | 3214882 | 2025-09-12 | Board meeting packet |   |   |   |
| AlderCreek\\Board\\Board\_Packet\_2025-10.pdf | 2875119 | 2025-10-10 | Board meeting packet |   |   |   |
| AlderCreek\\Board\\Board\_Packet\_2025-11.pdf | 3460207 | 2025-11-14 | Board meeting packet |   |   |   |
| AlderCreek\\Board\\Board\_Packet\_2025-12.pdf | 2990415 | 2025-12-12 | Board meeting packet |   |   |   |
| AlderCreek\\Board\\Board\_Packet\_2026-01.pdf | 4102338 | 2026-01-16 | Board meeting packet |   |   |   |
| AlderCreek\\Board\\Budget\_FY2026\_adopted.xlsx | 88214 | 2025-12-12 | Adopted budget by account |   |   |   |
| AlderCreek\\Board\\Millage\_Renewal\_FAQ.docx | 46120 | 2025-08-04 | Public handout |   |   |   |
| AlderCreek\\Circulation\\Circ\_Desk\_Manual\_v7.docx | 1288310 | 2025-05-19 | Desk procedures |   |   |   |
| AlderCreek\\Circulation\\Closing\_Checklist.docx | 31877 | 2024-11-02 | Desk checklist |   |   |   |
| AlderCreek\\Circulation\\Damaged\_Items\_2025.xlsx | 54906 | 2026-01-05 | Item barcodes and costs, no patron data |   |   |   |
| AlderCreek\\Circulation\\Fine\_Schedule\_2026.pdf | 112640 | 2026-01-02 | Public fee schedule |   |   |   |
| AlderCreek\\Circulation\\Holds\_Shelf\_Audit\_2026-01.xlsx | 39442 | 2026-01-29 | Item barcodes only |   |   |   |
| AlderCreek\\Circulation\\ILL\_Log\_2025.xlsx | 176210 | 2025-12-30 | Interlibrary loans by item and lending library |   |   |   |
| AlderCreek\\Circulation\\New\_Card\_Form\_blank.pdf | 98304 | 2024-06-11 | Blank form |   |   |   |
| AlderCreek\\Circulation\\Self\_Check\_Reset\_Steps.docx | 27530 | 2025-03-21 | Kiosk restart steps, no passwords |   |   |   |
| AlderCreek\\Collections\\Collections\_Procedure.docx | 61203 | 2025-07-01 | Steps for referring overdue accounts |   |   |   |
| AlderCreek\\Collections\\Collections\_Referral\_2025-07.xlsx | 41988 | 2025-07-08 | Overdue accounts sent to collection agency | Patron | 188 | name, street address, phone, date of birth, driver license no., balance |
| AlderCreek\\Collections\\Collections\_Referral\_2025-10.xlsx | 44120 | 2025-10-07 | Overdue accounts sent to collection agency | Patron | 203 | name, street address, phone, date of birth, driver license no., balance |
| AlderCreek\\Collections\\Collections\_Referral\_2026-01.xlsx | 46317 | 2026-01-13 | Overdue accounts sent to collection agency | Patron | 214 | name, street address, phone, date of birth, driver license no., balance |
| AlderCreek\\Patron\_Exports\\Expired\_Cards\_2025-12.csv | 35112 | 2026-01-03 | Cards expired in December | Patron | 418 | name, card no., expiry date, email |
| AlderCreek\\Patron\_Exports\\Patron\_Export\_2025-06-30.csv | 1163220 | 2025-07-01 | Quarterly patron extract | Patron | 6703 | name, street address, phone, email, date of birth, card no., expiry date |
| AlderCreek\\Patron\_Exports\\Patron\_Export\_2025-09-30.csv | 1178544 | 2025-10-01 | Quarterly patron extract | Patron | 6791 | name, street address, phone, email, date of birth, card no., expiry date |
| AlderCreek\\Patron\_Exports\\Patron\_Export\_2025-12-31.csv | 1187406 | 2026-01-02 | Quarterly patron extract | Patron | 6842 | name, street address, phone, email, date of birth, card no., expiry date |
| AlderCreek\\Patron\_Exports\\README\_export\_steps.txt | 1840 | 2024-01-09 | How to run the quarterly extract |   |   |   |
| AlderCreek\\Policies\\Behavior\_Policy\_2024.pdf | 204118 | 2024-04-18 | Public policy |   |   |   |
| AlderCreek\\Policies\\Circulation\_Policy\_2025.pdf | 231904 | 2025-02-20 | Public policy |   |   |   |
| AlderCreek\\Policies\\Collection\_Development\_2023.pdf | 318220 | 2023-09-21 | Public policy |   |   |   |
| AlderCreek\\Policies\\Meeting\_Room\_Policy.pdf | 154230 | 2022-10-20 | Public policy |   |   |   |
| AlderCreek\\Policies\\Privacy\_Policy\_2025.pdf | 187602 | 2025-02-20 | Public policy |   |   |   |
| AlderCreek\\Programs\\Feb\_Calendar\_2026.pdf | 1822004 | 2026-01-22 | Public calendar |   |   |   |
| AlderCreek\\Programs\\Grant\_Report\_STEM\_2025.docx | 402118 | 2025-11-03 | Grant narrative |   |   |   |
| AlderCreek\\Programs\\Movie\_License\_2026.pdf | 88105 | 2026-01-06 | License certificate |   |   |   |
| AlderCreek\\Programs\\Storytime\_Plans\_Winter.docx | 96411 | 2026-01-08 | Session plans |   |   |   |
| AlderCreek\\Programs\\Summer\_Reading\_2025\_Final.pptx | 9411702 | 2025-09-04 | Slides for board |   |   |   |
| AlderCreek\\Programs\\Volunteer\_Flyer.pdf | 711230 | 2025-10-28 | Public flyer |   |   |   |
| AlderCreek\\Staff\\Schedule\_2026-01.xlsx | 38122 | 2025-12-19 | Desk schedule, first names and shifts |   |   |   |
| AlderCreek\\Staff\\Schedule\_2026-02.xlsx | 38540 | 2026-01-23 | Desk schedule, first names and shifts |   |   |   |
| AlderCreek\\Staff\\Staff\_Contact\_List.xlsx | 22716 | 2026-01-12 | Alder Creek staff list | Employee | 14 | name, home address, home phone, emergency contact |
| AlderCreek\\Staff\\Training\_Log\_2025.xlsx | 29904 | 2025-12-29 | Course titles and dates by position |   |   |   |
| Common\\Cataloging\\Local\_Practices\_v12.pdf | 988214 | 2025-10-15 | Shared cataloging rules |   |   |   |
| Common\\Cataloging\\Item\_Type\_Codes.xlsx | 47710 | 2025-10-15 | Code table |   |   |   |
| Common\\Delivery\\Route\_Schedule\_2026.pdf | 166912 | 2026-01-05 | Van routes and stop times |   |   |   |
| Common\\Delivery\\Holiday\_Closings\_2026.xlsx | 28006 | 2025-12-08 | Closing dates by library |   |   |   |
| Common\\Help\\Remote\_Desktop\_Quick\_Guide.pdf | 622108 | 2025-04-02 | How to reach TLC-RDS01; gives host name, no passwords |   |   |   |
| Common\\Help\\VPN\_Setup\_Guide.pdf | 741335 | 2025-04-02 | FortiClient setup; gives gateway address, no passwords |   |   |   |
| Common\\Help\\Support\_Contacts.docx | 35204 | 2026-01-05 | Cooperative office desk lines and email |   |   |   |
| Common\\Meetings\\Directors\_Minutes\_2025-12.docx | 58410 | 2025-12-17 | Members meeting minutes |   |   |   |
| Common\\Meetings\\Directors\_Minutes\_2026-01.docx | 60133 | 2026-01-21 | Members meeting minutes |   |   |   |

**Sheet: Exports**

| Log exports pulled by Selam Washington, 2026-02-10, 12:20-13:00 |   |   |   |   |
|---|---|---|---|---|
| File | Source | Period | Time zone | What it holds |
| fw01\_sslvpn\_events.log | TLC-FW01, event log, subtype vpn | 2026-02-05 00:00 to 2026-02-10 12:00 | Eastern (tz="-0500") | All failed logins, tunnels up, down and statistics. "SSL VPN new connection" messages left out. |
| fw01\_traffic\_vpnpool\_rds01.log | TLC-FW01, forward traffic log | Same | Eastern | Source is the SSL VPN pool or TLC-RDS01. Closed sessions are written when they end; duration is in seconds. sentbyte is source to destination, rcvdbyte is destination to source. Traffic inside one network does not cross the firewall. |
| fw01\_ips.log | TLC-FW01, IPS log | Same | Eastern | All signatures, policy 30. |
| opac01\_access\_filtered.log | TLC-OPAC01, Apache access log | Same | Eastern | Every request from any address in the IPS log, plus every 4xx and 5xx response to anyone. The IPS drops a request before it reaches Apache. |
| windows\_security\_events\_utc.csv | TLC-DC01, TLC-FS01, TLC-RDS01, Security log | Same | UTC | Event IDs exported, where present: 4624, 4625, 4634, 4672, 4688, 4720, 4725, 4732, 4740, 5145. 4688 is audited on TLC-RDS01 only. 5145 is limited to share Members and user mcarlson; access mask 0x120089 is a file opened for reading, 0x100081 is a folder listing. |

## windows\_security\_events\_utc.csv

[Open the file](inputs/windows_security_events_utc.csv) · CSV table, 125 KB

| TimeCreatedUtc | Computer | EventRecordID | EventID | TaskCategory | Keywords | SubjectUserName | TargetUserName | LogonType | IpAddress | IpPort | LogonId | SubStatus | ShareName | RelativeTargetName | AccessMask |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-02-05T11:48:09.037Z | TLC-DC01 | 88412095 | 4624 | Logon | Audit Success |   | lkim | 3 | 10.20.10.1 | 57418 | 0x6812a32 |   |   |   |   |
| 2026-02-05T11:48:56.216Z | TLC-FS01 | 51730497 | 4624 | Logon | Audit Success |   | lkim | 3 | 10.212.134.200 | 53118 | 0x2bed17c |   |   |   |   |
| 2026-02-05T11:50:24.224Z | TLC-RDS01 | 20918839 | 4624 | Logon | Audit Success |   | lkim | 3 | 10.212.134.200 | 64599 | 0x8949f84 |   |   |   |   |
| 2026-02-05T11:50:26.019Z | TLC-RDS01 | 20918843 | 4624 | Logon | Audit Success |   | lkim | 10 | 10.212.134.200 | 0 | 0x82f5f04 |   |   |   |   |
| 2026-02-05T11:50:29.585Z | TLC-RDS01 | 20918873 | 4688 | Process Creation | Audit Success | lkim |   |   |   |   | 0x82f5f04 |   |   |   |   |
| 2026-02-05T11:51:31.358Z | TLC-RDS01 | 20918875 | 4688 | Process Creation | Audit Success | lkim |   |   |   |   | 0x82f5f04 |   |   |   |   |
| 2026-02-05T12:52:40.400Z | TLC-RDS01 | 20918899 | 4634 | Logoff | Audit Success |   | lkim | 10 |   |   | 0x82f5f04 |   |   |   |   |
| 2026-02-05T13:24:44.944Z | TLC-RDS01 | 20918936 | 4624 | Logon | Audit Success |   | sable-circ | 3 | 10.31.8.14 | 57222 | 0x70f3a76 |   |   |   |   |
| 2026-02-05T13:24:46.691Z | TLC-RDS01 | 20918968 | 4624 | Logon | Audit Success |   | sable-circ | 10 | 10.31.8.14 | 0 | 0x8418142 |   |   |   |   |
| 2026-02-05T13:24:49.068Z | TLC-RDS01 | 20919024 | 4688 | Process Creation | Audit Success | sable-circ |   |   |   |   | 0x8418142 |   |   |   |   |
| 2026-02-05T13:25:56.520Z | TLC-RDS01 | 20919027 | 4688 | Process Creation | Audit Success | sable-circ |   |   |   |   | 0x8418142 |   |   |   |   |
| 2026-02-05T13:26:36.057Z | TLC-RDS01 | 20919081 | 4688 | Process Creation | Audit Success | sable-circ |   |   |   |   | 0x8418142 |   |   |   |   |
| 2026-02-05T13:35:03.276Z | TLC-RDS01 | 20919085 | 4624 | Logon | Audit Success |   | hollis-circ | 3 | 10.31.7.30 | 53285 | 0x5478505 |   |   |   |   |
| 2026-02-05T13:35:05.749Z | TLC-RDS01 | 20919119 | 4624 | Logon | Audit Success |   | hollis-circ | 10 | 10.31.7.30 | 0 | 0x376f025 |   |   |   |   |
| 2026-02-05T13:35:08.442Z | TLC-RDS01 | 20919159 | 4688 | Process Creation | Audit Success | hollis-circ |   |   |   |   | 0x376f025 |   |   |   |   |
| 2026-02-05T13:35:38.964Z | TLC-RDS01 | 20919161 | 4688 | Process Creation | Audit Success | hollis-circ |   |   |   |   | 0x376f025 |   |   |   |   |
| 2026-02-05T13:44:02.267Z | TLC-RDS01 | 20919171 | 4624 | Logon | Audit Success |   | marl-circ | 3 | 10.31.5.12 | 61497 | 0x9cbafcd |   |   |   |   |
| 2026-02-05T13:44:04.287Z | TLC-RDS01 | 20919191 | 4624 | Logon | Audit Success |   | marl-circ | 10 | 10.31.5.12 | 0 | 0x935d0c4 |   |   |   |   |
| 2026-02-05T13:44:07.971Z | TLC-RDS01 | 20919210 | 4688 | Process Creation | Audit Success | marl-circ |   |   |   |   | 0x935d0c4 |   |   |   |   |
| 2026-02-05T13:44:24.972Z | TLC-RDS01 | 20919249 | 4688 | Process Creation | Audit Success | marl-circ |   |   |   |   | 0x935d0c4 |   |   |   |   |
| 2026-02-05T13:45:12.601Z | TLC-FS01 | 51730504 | 4624 | Logon | Audit Success |   | mcarlson | 3 | 10.31.4.22 | 56190 | 0x4556a4d |   |   |   |   |
| 2026-02-05T13:45:16.375Z | TLC-FS01 | 51730546 | 5145 | Detailed File Share | Audit Success | mcarlson |   |   | 10.31.4.22 |   | 0x4556a4d |   | \\\\\*\\Members | AlderCreek | 0x100081 |
| 2026-02-05T13:53:17.398Z | TLC-DC01 | 88412126 | 4624 | Logon | Audit Success |   | hollis-circ | 3 | 10.31.7.30 | 52587 | 0x70a686c |   |   |   |   |
| 2026-02-05T13:53:52.380Z | TLC-RDS01 | 20919294 | 4688 | Process Creation | Audit Success | marl-circ |   |   |   |   | 0x935d0c4 |   |   |   |   |
| 2026-02-05T13:57:24.513Z | TLC-DC01 | 88412151 | 4624 | Logon | Audit Success |   | bowen-circ | 3 | 10.31.2.15 | 50860 | 0x70f5da3 |   |   |   |   |
| 2026-02-05T13:57:45.796Z | TLC-DC01 | 88412170 | 4625 | Logon | Audit Failure |   | tjohnston | 3 | 10.20.5.27 | 56532 |   | 0xC000006A |   |   |   |
| 2026-02-05T14:15:44.596Z | TLC-RDS01 | 20919332 | 4634 | Logoff | Audit Success |   | sable-circ | 10 |   |   | 0x8418142 |   |   |   |   |
| 2026-02-05T14:23:29.688Z | TLC-FS01 | 51730551 | 4624 | Logon | Audit Success |   | rcunningham | 3 | 10.20.5.21 | 54266 | 0x4bf22b3 |   |   |   |   |
| 2026-02-05T14:27:45.156Z | TLC-FS01 | 51730610 | 4624 | Logon | Audit Success |   | iherrera | 3 | 10.20.5.25 | 64374 | 0x5e45f0b |   |   |   |   |
| 2026-02-05T14:31:02.287Z | TLC-FS01 | 51730648 | 5145 | Detailed File Share | Audit Success | mcarlson |   |   | 10.31.4.22 |   | 0x4556a4d |   | \\\\\*\\Members | AlderCreek\\Staff\\Schedule\_2026-02.xlsx | 0x120089 |
| 2026-02-05T14:56:06.877Z | TLC-FS01 | 51730708 | 4624 | Logon | Audit Success |   | swashington | 3 | 10.20.5.22 | 53550 | 0x91324bc |   |   |   |   |
| 2026-02-05T15:00:22.368Z | TLC-DC01 | 88412218 | 4624 | Logon | Audit Success |   | bowen-circ | 3 | 10.31.2.15 | 50396 | 0x6abefd7 |   |   |   |   |
| 2026-02-05T15:08:23.441Z | TLC-FS01 | 51730710 | 4624 | Logon | Audit Success |   | awhitfield | 3 | 10.31.4.11 | 52083 | 0x452f043 |   |   |   |   |
| 2026-02-05T15:09:23.721Z | TLC-FS01 | 51730763 | 4624 | Logon | Audit Success |   | sable-circ | 3 | 10.31.8.14 | 56157 | 0x96b6b3b |   |   |   |   |
| 2026-02-05T15:10:36.462Z | TLC-FS01 | 51730788 | 4624 | Logon | Audit Success |   | awhitfield | 3 | 10.31.4.11 | 59934 | 0x2c54d9e |   |   |   |   |
| 2026-02-05T15:10:45.431Z | TLC-RDS01 | 20919364 | 4624 | Logon | Audit Success |   | mcarlson | 3 | 10.31.4.22 | 63924 | 0x83c6d84 |   |   |   |   |
| 2026-02-05T15:10:47.730Z | TLC-RDS01 | 20919393 | 4624 | Logon | Audit Success |   | mcarlson | 10 | 10.31.4.22 | 0 | 0x58df468 |   |   |   |   |
| 2026-02-05T15:10:50.083Z | TLC-RDS01 | 20919425 | 4688 | Process Creation | Audit Success | mcarlson |   |   |   |   | 0x58df468 |   |   |   |   |
| 2026-02-05T15:11:31.799Z | TLC-RDS01 | 20919436 | 4688 | Process Creation | Audit Success | mcarlson |   |   |   |   | 0x58df468 |   |   |   |   |
| 2026-02-05T15:14:02.024Z | TLC-RDS01 | 20919474 | 4634 | Logoff | Audit Success |   | marl-circ | 10 |   |   | 0x935d0c4 |   |   |   |   |
| 2026-02-05T15:17:03.104Z | TLC-RDS01 | 20919489 | 4634 | Logoff | Audit Success |   | hollis-circ | 10 |   |   | 0x376f025 |   |   |   |   |
| 2026-02-05T15:17:14.737Z | TLC-FS01 | 51730809 | 4624 | Logon | Audit Success |   | hollis-circ | 3 | 10.31.7.30 | 54380 | 0x9baad2a |   |   |   |   |
| 2026-02-05T15:19:21.794Z | TLC-FS01 | 51730858 | 4624 | Logon | Audit Success |   | sable-circ | 3 | 10.31.8.14 | 60322 | 0x645cd40 |   |   |   |   |
| 2026-02-05T15:22:57.254Z | TLC-FS01 | 51730892 | 4624 | Logon | Audit Success |   | dfriedman | 3 | 10.20.5.23 | 58534 | 0x637b64a |   |   |   |   |
| 2026-02-05T15:33:26.269Z | TLC-FS01 | 51730946 | 4624 | Logon | Audit Success |   | cutler-circ | 3 | 10.31.3.18 | 55034 | 0x9951716 |   |   |   |   |
| 2026-02-05T15:36:29.642Z | TLC-DC01 | 88412277 | 4624 | Logon | Audit Success |   | pineridge-circ | 3 | 10.31.6.20 | 60471 | 0x88e563f |   |   |   |   |
| 2026-02-05T15:36:30.404Z | TLC-FS01 | 51730964 | 4624 | Logon | Audit Success |   | pineridge-circ | 3 | 10.31.6.20 | 57740 | 0x58a70b8 |   |   |   |   |
| 2026-02-05T15:40:42.071Z | TLC-FS01 | 51731011 | 4624 | Logon | Audit Success |   | tjohnston | 3 | 10.20.5.27 | 62568 | 0x4385c52 |   |   |   |   |
| 2026-02-05T15:43:45.641Z | TLC-RDS01 | 20919496 | 4634 | Logoff | Audit Success |   | mcarlson | 10 |   |   | 0x58df468 |   |   |   |   |
| 2026-02-05T15:49:13.133Z | TLC-RDS01 | 20919509 | 4624 | Logon | Audit Success |   | pineridge-circ | 3 | 10.31.6.20 | 63517 | 0x2b7e72c |   |   |   |   |
| 2026-02-05T15:49:15.610Z | TLC-RDS01 | 20919530 | 4624 | Logon | Audit Success |   | pineridge-circ | 10 | 10.31.6.20 | 0 | 0x74840d4 |   |   |   |   |
| 2026-02-05T15:49:18.791Z | TLC-RDS01 | 20919533 | 4688 | Process Creation | Audit Success | pineridge-circ |   |   |   |   | 0x74840d4 |   |   |   |   |
| 2026-02-05T15:50:17.569Z | TLC-RDS01 | 20919584 | 4688 | Process Creation | Audit Success | pineridge-circ |   |   |   |   | 0x74840d4 |   |   |   |   |
| 2026-02-05T15:52:17.157Z | TLC-RDS01 | 20919587 | 4688 | Process Creation | Audit Success | pineridge-circ |   |   |   |   | 0x74840d4 |   |   |   |   |
| 2026-02-05T15:52:17.459Z | TLC-FS01 | 51731046 | 4624 | Logon | Audit Success |   | khernandez | 3 | 10.20.5.24 | 61166 | 0x61a100c |   |   |   |   |
| 2026-02-05T15:55:42.381Z | TLC-FS01 | 51731063 | 5145 | Detailed File Share | Audit Success | mcarlson |   |   | 10.31.4.22 |   | 0x4556a4d |   | \\\\\*\\Members | AlderCreek\\Circulation\\Holds\_Shelf\_Audit\_2026-01.xlsx | 0x120089 |
| 2026-02-05T15:55:42.826Z | TLC-FS01 | 51731118 | 5145 | Detailed File Share | Audit Success | mcarlson |   |   | 10.31.4.22 |   | 0x4556a4d |   | \\\\\*\\Members | AlderCreek\\Circulation\\Holds\_Shelf\_Audit\_2026-01.xlsx | 0x120089 |
| 2026-02-05T16:03:46.945Z | TLC-DC01 | 88412296 | 4624 | Logon | Audit Success |   | marl-circ | 3 | 10.31.5.12 | 54545 | 0x87a95b6 |   |   |   |   |
| 2026-02-05T16:11:55.735Z | TLC-DC01 | 88412330 | 4624 | Logon | Audit Success |   | tjohnston | 3 | 10.20.5.27 | 52225 | 0x89b272c |   |   |   |   |

… (892 more rows and more columns in the original file)
