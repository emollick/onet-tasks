# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DN-036-deployment-note.docx

[Open the file](inputs/DN-036-deployment-note.docx) · Word document, 38 KB

Prepared by Jordan Harris, Moxee Lot & Bale Software LLC. Revision C, 30 January 2026.

#### 1. Purpose

The Gateway takes bale scans from the warehouse and the growers' yards, takes certificates of analysis (COAs) from outside laboratories, and issues lot certificates to brewers. This note records how release 3.6 is installed at Ahtanum Ridge.

#### 2. Containers

| Container | Image        | Function                                                                          | Listens on                   |
|-----------|--------------|-----------------------------------------------------------------------------------|------------------------------|
| edge      | gateway-edge | Ends TLS and passes /v1/ to api                                                   | 443                          |
| api       | gateway-app  | Scan and COA intake, lot certificate links                                        | 3000, container network only |
| worker    | gateway-app  | Reads COA files, resizes bale tag photos, renders certificates, sends lot notices | nothing                      |
| admin     | gateway-app  | Administration console for site staff                                             | 8443                         |

The api and the worker share a job queue on the "back" network. The worker picks up each COA and each photo within a few seconds of its arrival. Nobody opens or approves the file first.

#### 3. Host and network

One virtual machine, bt-gw01, at the merchant's Terrace Heights warehouse. It has two interfaces: ens160, 10.20.5.10, which the perimeter router maps one-to-one to a public address with all ports forwarded, and ens192, 192.168.40.10, on the management VLAN. The router does no filtering for this host.

Filtering is done on the host with ufw. The rules in force are:

| To                 | Action   | From            |
|--------------------|----------|-----------------|
| 443/tcp            | ALLOW IN | Anywhere        |
| 22/tcp on ens192   | ALLOW IN | 192.168.40.0/24 |
| 8443/tcp on ens192 | ALLOW IN | 192.168.40.0/24 |
| default            | DENY IN  | Anywhere        |

The containers run under Docker Engine 24 with its default network settings. The daemon configuration file is empty. The console is for use from the management VLAN only.

#### 4. Who connects

| Party                    | How                                                      | Credential                                                                                      |
|--------------------------|----------------------------------------------------------|-------------------------------------------------------------------------------------------------|
| Handheld scanners (140)  | mqtts to the broker, and HTTPS to /v1/scan and /v1/photo | Device token, checked before any body is read                                                   |
| Outside laboratories (2) | HTTPS to /v1/coa                                         | Laboratory key, a field in the multipart form                                                   |
| Brewers                  | HTTPS to certificate links                               | None. The link is the credential                                                                |
| Site administrators (3)  | Console                                                  | User name and password, then a signed session token. All three hold the Site Administrator role |

A COA is passed to the worker only after its laboratory key has been accepted. A photo is passed to the worker only after the device token has been accepted. On the console, COA profiles (YAML) can be posted only by a signed-in Site Administrator. Every other console page except sign-in also needs a session. The worker sends lot notices to brewer endpoints outward over TLS.

#### 5. Laboratory files

Laboratories send COAs as CSV, XLSX or XML according to the adapters switched on for the site. A laboratory may include its logo as a PNG with the COA. Where certs.embed_lab_logo is on, the worker hands that PNG to LabelPress unchanged, and LabelPress places it on the lot certificate. No other outside image or font reaches LabelPress. COA tables are typeset from our own templates.

#### 6. Change control

gateway.yaml and edge.conf are inside the images and change only with a release. site.yaml is on the host and is maintained by the merchant's administrators, who do not tell us of every edit.

#### Appendix A. Routes registered

| Container | Method and pattern                     | Use                     |
|-----------|----------------------------------------|-------------------------|
| api       | POST /v1/scan                          | Scan batch              |
| api       | POST /v1/photo/:bale                   | Bale tag photo          |
| api       | POST /v1/coa                           | COA upload              |
| api       | GET /v1/coa/:id/status                 | Upload status           |
| api       | GET /v1/lots/:lot                      | Lot summary             |
| api       | GET /v1/lots/:lot/bales                | Bales in a lot          |
| api       | GET /v1/lots/:lot/bales/:bale          | One bale                |
| api       | GET /v1/cert/:lot                      | Current lot certificate |
| api       | GET /v1/cert/:lot/:rev.pdf             | Certificate by revision |
| api       | GET /v1/cert/:lot-:bale/label          | Single bale label       |
| api       | GET /v1/go/:code                       | Short link for brewers  |
| api       | GET /v1/health                         | Health check            |
| admin     | GET /signin, POST /signin              | Sign-in                 |
| admin     | GET /sites/:id                         | Site settings           |
| admin     | GET /profiles, POST /profiles/:name    | COA profiles            |
| admin     | GET /devices, POST /devices/:id/revoke | Scanner tokens          |
| admin     | GET /jobs/:id                          | Job detail              |

#### Appendix B. Revision history

| Rev | Date             | Change                             |
|-----|------------------|------------------------------------|
| A   | 12 November 2025 | First issue for 3.6                |
| B   | 9 January 2026   | Second laboratory added            |
| C   | 30 January 2026  | Router rule and route list updated |

## RE-component-review-3.6.0.eml

[Open the file](inputs/RE-component-review-3.6.0.eml) · email, 2 KB

```
From: Andre Daniels <adaniels@moxeelotandbale.com>
To: Carol Chapman <cchapman@moxeelotandbale.com>
Cc: Jordan Harris <jharris@moxeelotandbale.com>, Tamika Fox <tfox@moxeelotandbale.com>
Date: Fri, 06 Feb 2026 16:48:12 -0800
Subject: RE: Component review for 3.6.0 (Ahtanum Ridge)

Carol,

The files are in the ticket folder. These are my notes on the scan, for whoever
takes the review.

- The scan has 29 findings. Most of them are noise, as they were for 3.5.2. I
  would start from the 3.5.2 register and carry the answers over.
- jotsign: we pin the algorithm to HS256, so 0644 and 0645 don't apply.
- sheetloom and xmlreed: the scanner finds no path to either. XML import is off
  in gateway.yaml.
- tarnyaml: we are on 3.14.1, which has the fix.
- docspindle and testbarrel are dev dependencies and are not in the image.
- SVG is off for photos, so imgcrop doesn't apply.
- The console is on the management VLAN behind ufw. I'd score everything in
  admin as adjacent.
- pathglob: our routes are plain, nothing unusual in them.
- ledgerfmt is our own package. It only shares a name with the public one.
- LabelPress: Calder sent their own advisory statement, so that one is covered.
- multibin is real, and I have wanted to replace it for a year.

Jordan and I have 36 hours between us before the freeze on 6 March. Jordan's
sheet has the options. Not everything on it will fit.

Andre


On Fri, Feb 6, 2026 at 2:05 PM, Tamika Fox <tfox@moxeelotandbale.com> wrote:
> Folake Bryant rang this morning. She would like the statement by the 20th as
> the schedule says, and she will read every line of it. She also said the
> logos on the lot certificates came out well in the trial.
>
> Tamika

> On Fri, Feb 6, 2026 at 11:30 AM, Carol Chapman <cchapman@moxeelotandbale.com> wrote:
>> Andre, Jordan,
>>
>> Please put the 3.6.0 component files in one folder today. I will raise the
>> work order on Monday.
>>
>> Carol
```

## ahtanum-ridge-schedule-F.pdf

[Open the file](inputs/ahtanum-ridge-schedule-F.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Ahtanum Ridge Hop Merchants, Inc.  Agreement AR-2025-118, Schedule F, issue 2
Page 1
Schedule F: Software Component Security
To Agreement AR-2025-118 between Ahtanum Ridge Hop Merchants, Inc. ("the Merchant") and Moxee Lot
& Bale Software LLC ("the Supplier"). Issue 2, 19 January 2026. Merchant's contact: Folake Bryant,
Information Security and Compliance.
F1. The Statement
F1.1 Before go-live the Supplier shall give the Merchant a Component Security Statement ("the Statement")
for the release to be installed.
F1.2 The Statement covers every container image in the release and every third-party component within it,
including components carried inside other components. The Supplier shall say plainly where its bill of
materials does not reach.
F1.3 Each advisory is given one disposition for each place in which the component occurs, since the same
component may be used differently in different places. Advisories that describe the same fault are reported
once, with all identifiers.
F1.4 The Statement stands for twelve months from its date unless the Supplier replaces it.
F1.5 The Statement describes the release as built on the date of the Statement. Intended changes are
described as intended changes.
F2. Dispositions
F2.1 The Supplier shall use the recognised VEX status values and, for every Not Affected disposition, one of
the recognised VEX justifications, with the evidence in a sentence.
F2.2 A component shall not be reported Not Affected on the strength of a setting that the Merchant's own
administrators can change. Such an item is Affected until the Supplier fixes the setting in the release.
F2.3 The result of an automated tool is not evidence by itself.
F3. Scoring
F3.1 Every Affected item carries a CVSS v3.1 Environmental Score with its full vector. Temporal metrics are
left Not Defined. The base vector is the one published with the advisory.
F3.2 Modified Attack Vector may differ from the base value only as Annex 1 allows, and only where the
restriction is effective in the configuration supplied.
F3.3 Modified Privileges Required may be raised only where the credential is checked before the affected
code is reached. Use High for a credential held only by Site Administrators and Low for any other.
F3.4 All other modified base metrics are left at the base value.
F3.5 Security Requirements are taken from Annex 2 for the function in which the affected code runs. Where
a requirement varies over the year, use the most demanding value that applies at any time while the
Statement stands.
F4. Acceptance
F4.1 No release goes live with an Affected item scored 7.0 or higher.

--- page 2 of 2 ---
Ahtanum Ridge Hop Merchants, Inc.  Agreement AR-2025-118, Schedule F, issue 2
Page 2
F4.2 An Affected item scored 4.0 to 6.9 may go live if an interim mitigation is in place at go-live, or the
Supplier states why none is practicable, and a correction date is given that is no later than 90 days after
go-live.
F4.3 An Affected item scored below 4.0 is listed. No date is required.
F4.4 Go-live is planned for 16 March 2026. The first Statement is due on 20 February 2026.
F5. Certificates
F5.1 Lot certificates carry the mark of the laboratory that made the analysis. With the Merchant's written
agreement, obtained in advance, the mark may be left off for up to 60 days, provided the laboratory is named
in text.
F5.2 Laboratories choose their own file format. The Supplier shall accept CSV, XLSX and XML.
F6. Confidence
F6.1 The Statement may be shown to the Merchant's insurers and to brewers. It should not hold detail that
would help a person misuse an item still open.
Annex 1. Attack vector by zone
Zone
Meaning
Modified Attack Vector
Outside
Input can arrive from the internet, directly or passed on by another
container
Network (base value)
Management
The service can be reached only from the management VLAN
Adjacent
Host
The service can be reached only by a user signed in on the host
Local
Annex 2. Security Requirements by function
Function
Container
Confidentiality
Integrity
Availability
Intake and certificate links
api
Medium
High
High from 15 August to 15 October,
otherwise Medium
TLS and forwarding
edge
Medium
Medium
As for intake
COA reading, photos,
certificates, notices
worker
Medium
High
Medium
Administration
admin
High
High
Low
```

## change-options-3.6.1.xlsx

[Open the file](inputs/change-options-3.6.1.xlsx) · Excel workbook, 7 KB

**Sheet: Options**

| Ref | Change | Needs | Hours | Remark |
|---|---|---|---|---|
| R01 | Upgrade multibin 1.4.4 to 2.0.2 | routewell 4.19.0 or later | 10 | Upload handler rewritten for the new interface |
| R02 | Upgrade routewell 4.17.3 to 4.19.2 |   | 8 | Lockfile resolves pathglob 0.1.12 |
| R03 | Upgrade routewell to 5.0.1 |   | 30 | All route files change. Lockfile resolves pathglob 8.0.0 |
| R04 | Pass an explicit algorithms list in admin/auth/signin.js |   | 3 | HS256, as in api |
| R05 | Upgrade jotsign 8.5.1 to 9.0.2 | Re-issue of keys to 140 handheld scanners | 12 | Does not include the field visits |
| R06 | Upgrade sheetloom 0.18.5 to 0.20.2 |   | 4 | Lockfile resolves crumbzip 3.0.1 |
| R07 | Upgrade sheetloom 0.18.5 to 0.20.3 |   | 6 | Lockfile resolves crumbzip 3.1.0 |
| R08 | Upgrade LabelPress 7.4.0 to 7.4.3 |   | 9 | All 11 certificate templates re-proofed |
| R09 | Set certs.embed\_lab\_logo: false and lock it |   | 2 | Includes proof of the affected template |
| R10 | Rebuild edge image on current Kestrel 12 base |   | 3 |   |
| R11 | Remove http2 from edge.conf |   | 1 | Portal pages load more slowly |
| R12 | Publish admin on the management address only (compose.yaml) |   | 1 | 192.168.40.10:8443:8443 |
| R13 | Upgrade sesskeep 1.17.3 to 2.0.1 |   | 14 | Session store migration |
| R14 | Set photos.allow\_svg: false in the locked list |   | 1 |   |
| R15 | Set lab\_import.xml.reject\_doctype: true and lock it |   | 1 | Setting exists in coa-adapters 2.3.0. Refuses the file before parsing |
| R16 | Upgrade xmlreed 1.2.0 to 1.3.0 |   | 5 |   |
| R17 | Upgrade imgcrop 0.32.6 to 0.33.4 |   | 6 |   |
| R18 | Move queuefern 3.2.0-rc.1 to 3.2.0 |   | 2 |   |
| R19 | Rebuild app image on current Kestrel 12 base |   | 5 | Brings libcurlew4 7.88.1-10+kst12u1 |
| R20 | Upgrade tarnyaml in coa-profile to 3.14.1 |   | 3 |   |

**Sheet: Capacity**

| Item | Value |
|---|---|
| Engineering hours available before freeze (Daniels and Harris together) | 36 |
| Code freeze for 3.6.1 | 2026-03-06 |
| Go-live, Ahtanum Ridge | 2026-03-16 |
| Hours in "Options" | Include code, build, regression and review |
| Next release after 3.6.1 (3.7.0) | 2026-05-08 |
| Prepared | J. Harris, 2026-02-06 |

## component-register-3.5.2.xlsx

[Open the file](inputs/component-register-3.5.2.xlsx) · Excel workbook, 7 KB

**Sheet: Register 3.5.2**

| Advisory | Component | Version | Status | Justification | Score | Basis |
|---|---|---|---|---|---|---|
| OCA-2025-0871 | multibin | 1.4.4 | Affected |   | 7.5 | Correct in 3.6 |
| OCA-2025-0644 | jotsign | 8.5.1 | Not affected | vulnerable\_code\_not\_in\_execute\_path |   | Algorithms pinned in api/auth/device.js |
| OCA-2025-0645 | jotsign | 8.5.1 | Not affected | vulnerable\_code\_not\_in\_execute\_path |   | HS256 only |
| OCA-2025-1022 | xmlreed | 1.2.0 | Not affected | vulnerable\_code\_not\_in\_execute\_path |   | XML adapter not enabled at any site |
| OCA-2025-0790 | sheetloom | 0.18.5 | Not affected | vulnerable\_code\_not\_in\_execute\_path |   | Used to write the export workbook only |
| OCA-2025-0702 | routewell | 4.17.3 | Affected |   | 6.1 | Correct in 3.6 |
| OCA-2025-0958 | sesskeep | 1.17.3 | Affected |   | 5.3 | Console not reachable from outside |
| OCA-2025-0680 | mqlane | 4.3.7 | Not affected | vulnerable\_code\_not\_in\_execute\_path |   | mqtts only |
| OCA-2025-0491 | testbarrel | 29.1.0 | Not affected | component\_not\_present |   | Build stage only |
| OCA-2025-0927 | docspindle | 4.18.3 | Not affected | component\_not\_present |   | Development only |
| OCA-2025-0603 | spawnwell | 7.0.3 | Not affected | vulnerable\_code\_not\_in\_execute\_path |   | Linux only |
| OCA-2025-0915 | libtarnxml2 | 2.9.14+dfsg-1.3\~kst12u2 | Fixed |   |   | Distribution patch |
| OCA-2025-1066 | imgcrop | 0.32.6 | Not affected | vulnerable\_code\_not\_in\_execute\_path |   | SVG off in gateway.yaml |
| OCA-2025-0988 | cronkeep | 2.4.0 | Not affected | vulnerable\_code\_not\_in\_execute\_path |   | Library use only |

**Sheet: Issue**

| Product | BaleTrace Gateway 3.5.2 |
|---|---|
| Issued | 2025-12-12 |
| Prepared by | A. Daniels |
| Issued to | General release. No merchant-specific schedule applied |
| Scores | Base scores |

## componentsift-gateway-app-3.6.0.xlsx

[Open the file](inputs/componentsift-gateway-app-3.6.0.xlsx) · Excel workbook, 13 KB

**Sheet: Scan info**

| Item | Value |
|---|---|
| Tool | ComponentSift 5.11 (command line) |
| Run by | jharris |
| Run at | 2026-02-05 15:12 PST |
| Target 1 | registry.moxeelotandbale.com/gateway-app:3.6.0 (final image) |
| Target 2 | gateway-app build stage, /build |
| Advisory source | OCA, synced 2026-02-05 |
| Matching | npm: package name and version; OS: upstream version |
| Pre-release versions | compared as the release they precede |
| Nested archives / native binaries | not opened |
| Distribution data | Suppression rules only |
| Call paths | Static analysis of /app from the three entry points: api.js, worker.js, admin.js |
| Dynamic requires | Not followed. Listed on sheet "Unresolved" |
| Findings | 29 |
| Suppressed | 3 |

**Sheet: Findings**

| Advisory | Package | Installed | Fixed in | Severity | Base score | Vector | Location | Summary |
|---|---|---|---|---|---|---|---|---|
| OCA-2025-0816 | ledgerfmt | 1.4.2 | 1.9.0 | Critical | 9.8 | CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H | /app/node\_modules/@moxee/ledgerfmt | Template evaluation in number formats |
| OCA-2025-0491 | testbarrel | 29.1.0 | 29.4.3 | High | 7.8 | CVSS:3.1/AV:L/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:H | /build/node\_modules/testbarrel | Temporary files created with wide permissions |
| OCA-2025-0603 | spawnwell | 7.0.3 | 7.0.5 | High | 7.8 | CVSS:3.1/AV:L/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:H | /app/node\_modules/spawnwell | Argument quoting on Windows |
| OCA-2025-0461 | colordrop | 1.4.0 | 1.4.2 | High | 7.5 | CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:H/A:N | /app/node\_modules/colordrop | Settings merge alters shared properties |
| OCA-2025-0533 | tarnyaml | 3.12.0 | 3.14.0 | High | 7.5 | CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N/A:H | /app/node\_modules/@moxee/coa-profile/node\_modules/tarnyaml | Excessive expansion of aliases |
| OCA-2025-0555 | dayshift | 2.29.4 | 2.29.9 | High | 7.5 | CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N/A:H | /app/node\_modules/dayshift | Slow parsing of long date strings |
| OCA-2025-0680 | mqlane | 4.3.7 | 4.3.8 | High | 7.5 | CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N/A:H | /app/node\_modules/mqlane | WebSocket transport does not bound message size |
| OCA-2025-0790 | sheetloom | 0.18.5 | 0.20.2 | High | 7.5 | CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:H/A:N | /app/node\_modules/sheetloom | Object properties altered while reading a workbook |
| OCA-2025-0871 | multibin | 1.4.4 | 2.0.2 | High | 7.5 | CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N/A:H | /app/node\_modules/multibin | Resource exhaustion while parsing multipart bodies |
| OCA-2025-0915 | libtarnxml2 | 2.9.14+dfsg-1.3\~kst12u2 | 2.10.4 | High | 7.5 | CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N/A:H | /var/lib/dpkg/status | Recursion limit not applied to nested entities |
| OCA-2025-1022 | xmlreed | 1.2.0 | 1.3.0 | High | 7.5 | CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N | /app/node\_modules/xmlreed | External entities resolved by default |
| OCA-2025-1066 | imgcrop | 0.32.6 | 0.33.4 | High | 7.5 | CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N | /app/node\_modules/imgcrop | Local files disclosed through SVG input |
| OCA-2025-1098 | pathglob | 0.1.7 | 0.1.10 | High | 7.5 | CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N/A:H | /app/node\_modules/pathglob | Slow matching for some route patterns |
| OCA-2025-1140 | libhpackle14 | 1.52.0-1+kst12u10 | 1.61.0 | High | 7.5 | CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N/A:H | /var/lib/dpkg/status | Excessive processing of HTTP/2 header frames |
| OCA-2025-0644 | jotsign | 8.5.1 | 9.0.0 | High | 7.4 | CVSS:3.1/AV:N/AC:H/PR:N/UI:N/S:U/C:H/I:H/A:N | /app/node\_modules/jotsign | Token verification accepts algorithms the caller did not intend |
| OCA-2025-0734 | pgferry | 8.11.0 | 8.11.2 | High | 7.4 | CVSS:3.1/AV:N/AC:H/PR:N/UI:N/S:U/C:H/I:H/A:N | /app/node\_modules/pgferry | Native binding skips server name check |
| OCA-2025-0702 | routewell | 4.17.3 | 4.19.2 | Medium | 6.1 | CVSS:3.1/AV:N/AC:L/PR:N/UI:R/S:C/C:L/I:L/A:N | /app/node\_modules/routewell | Redirect target not fully normalised |
| OCA-2025-0927 | docspindle | 4.18.3 | 5.11.1 | Medium | 6.1 | CVSS:3.1/AV:N/AC:L/PR:N/UI:R/S:C/C:L/I:L/A:N | /app/node\_modules/docspindle | Documentation viewer renders unescaped text |
| OCA-2025-0645 | jotsign | 8.5.1 | 9.0.0 | Medium | 5.9 | CVSS:3.1/AV:N/AC:H/PR:L/UI:N/S:U/C:L/I:H/A:N | /app/node\_modules/jotsign | Weak asymmetric key types accepted |
| OCA-2025-1011 | fetchwell | 1.6.2 | 1.15.6 | Medium | 5.9 | CVSS:3.1/AV:N/AC:H/PR:N/UI:N/S:U/C:H/I:N/A:N | /app/node\_modules/fetchwell | Credentials kept across redirects |
| OCA-2025-1048 | labelpress | 7.4.0 | 7.4.3 | Medium | 5.8 | CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:C/C:L/I:N/A:N | /app/node\_modules/labelpress | Remote assets fetched without an address check |
| OCA-2025-0588 | libloginkey0 | 1.5.2-6+kst12u1 | 1.5.3 | Medium | 5.5 | CVSS:3.1/AV:L/AC:L/PR:L/UI:N/S:U/C:H/I:N/A:N | /var/lib/dpkg/status | Account lookup helper prints more than it should |
| OCA-2025-1187 | winnowlog | 3.8.2 | 3.11.0 | Medium | 5.5 | CVSS:3.1/AV:L/AC:L/PR:L/UI:N/S:U/C:H/I:N/A:N | /app/node\_modules/winnowlog | Rotated log files are world readable |
| OCA-2025-1203 | winnowlog | 3.8.2 | 3.11.0 | Medium | 5.5 | CVSS:3.1/AV:L/AC:L/PR:L/UI:N/S:U/C:H/I:N/A:N | /app/node\_modules/winnowlog | Incorrect permissions on log archives |
| OCA-2025-0520 | uuidish | 8.3.2 | 9.0.1 | Medium | 5.3 | CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:L/A:N | /app/node\_modules/uuidish | Output buffer bounds not checked |
| OCA-2025-0899 | mailquill | 6.9.8 | 6.9.15 | Medium | 5.3 | CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:L/A:N | /app/node\_modules/mailquill | Group address parsing |
| OCA-2025-0958 | sesskeep | 1.17.3 | 2.0.0 | Medium | 5.3 | CVSS:3.1/AV:N/AC:H/PR:N/UI:R/S:U/C:H/I:N/A:N | /app/node\_modules/sesskeep | Session identifier not renewed at sign-in |
| OCA-2025-0988 | cronkeep | 2.4.0 | 2.5.1 | Medium | 5.3 | CVSS:3.1/AV:L/AC:L/PR:L/UI:N/S:U/C:L/I:L/A:L | /app/node\_modules/cronkeep | Command-line tool trusts the working directory |
| OCA-2025-0839 | tarsel | 1.34+dfsg-1.2+kst12u1 | 1.35 | Medium | 4.4 | CVSS:3.1/AV:L/AC:L/PR:N/UI:R/S:U/C:N/I:L/A:L | /var/lib/dpkg/status | Archive header read past its end |

**Sheet: Suppressed**

| Advisory | Package | Installed | Rule | Reason |
|---|---|---|---|---|
| OCA-2025-1171 | libcurlew4 | 7.88.1-10\~kst12u5 | distro-fixed | Installed revision matches distribution fix 7.88.1-10 |
| OCA-2025-0760 | libglyphon6 | 2.12.1+dfsg-5+kst12u3 | distro-fixed | Installed revision matches distribution fix 2.12.1+dfsg-5+kst12u3 |
| OCA-2025-1119 | libsablessl3 | 3.0.11-1\~kst12u3 | distro-fixed | Installed revision matches distribution fix 3.0.11-1\~kst12u3 |

**Sheet: Call paths**

| Package | Container | Result | Call site | Arguments / remark |
|---|---|---|---|---|
| routewell | api | path found | api/routes/links.js:22 | res.redirect(target), where target is taken from req.query.next |
| routewell | admin | path found | admin/server.js:14 | no call to redirect() |
| pathglob | api | path found | via routewell | patterns as registered in api/routes/\*.js |
| pathglob | admin | path found | via routewell | patterns as registered in admin/server.js |
| multibin | api | path found | api/routes/coa.js:17 | upload.single("file") ahead of requireLabKey |
| jotsign | api | path found | api/auth/device.js:31 | verify(token, key, { algorithms: \["HS256"\] }) |
| jotsign | admin | path found | admin/auth/signin.js:58 | verify(token, key) |
| xmlreed | worker | no static path |   |   |
| sheetloom | worker | no static path |   |   |
| crumbzip | worker | no static path |   |   |
| sesskeep | admin | path found | admin/server.js:27 | cookie session for console |
| tarnyaml 3.14.1 | api, worker, admin | path found | lib/config.js:9 | load of gateway.yaml and site.yaml |
| tarnyaml 3.12.0 | admin | path found | admin/profiles.js:40 | via @moxee/coa-profile, load(req.body) |
| imgcrop | worker | path found | worker/photos.js:12 | SVG branch guarded by cfg.photos.allow\_svg |
| queuefern | worker | path found | worker.js:19 | consumer loop and retry handling |
| mqlane | api | path found | api/scanners.js:8 | connect("mqtts://...") |
| winnowlog | api, worker, admin | path found | lib/log.js:5 | Console transport only |
| docspindle | (all) | no static path |   |   |
| dayshift | api, worker | path found | lib/dates.js:3 |   |
| spawnwell | worker | path found | via imgcrop | platform check at load |
| cronkeep | worker | path found | worker.js:44 | library interface, schedule() only |
| pgferry | api, worker, admin | path found | lib/db.js:6 | default client. pgferry-native not installed |
| labelpress | worker | path found | worker/certs.js:33 | render(template, data, opts) |
| @moxee/ledgerfmt | worker | path found | worker/certs.js:11 |   |
| colordrop | api, worker, admin | path found | via winnowlog | argument is a constant in lib/log.js |
| uuidish | api, worker | path found | lib/ids.js:2 | v4() only |
| mailquill | admin | path found | admin/alerts.js:20 | to: constant support address |
| fetchwell | worker | path found | worker/notify.js:15 | maxRedirects: 0 |
| libcurlew4 | worker | path found | worker/notify-batch.js:27 | native binding. Outbound lot notices to brewer endpoints, TLS options set per brewer |
| libtarnxml2 | (none) | no static path |   |   |
| libhpackle14 | (none) | no static path |   | loaded by libcurlew4 |
| tarsel | (none) | no static path |   |   |
| libloginkey0 | (none) | no static path |   |   |

**Sheet: Unresolved**

| File | Line | Expression | Container |
|---|---|---|---|
| worker/lib/adapters/index.js | 41 | require('@moxee/coa-adapters/' + name)   // name from cfg.lab\_import.adapters | worker |
| lib/plugins.js | 12 | require(path.join(PLUGIN\_DIR, f))   // PLUGIN\_DIR empty in image | api, worker |

## gateway-3.6.0-config-bundle.txt

[Open the file](inputs/gateway-3.6.0-config-bundle.txt) · text, 3 KB

```
# gateway-3.6.0 configuration as it will be installed at Ahtanum Ridge
# collected by jharris 2026-02-05 from tag v3.6.0 and the site repository

==> compose.yaml <==
name: baletrace-gateway
services:
  edge:
    image: registry.moxeelotandbale.com/gateway-edge:3.6.0
    ports:
      - "443:443"
    networks: [front]
    read_only: true
    restart: unless-stopped
  api:
    image: registry.moxeelotandbale.com/gateway-app:3.6.0
    command: ["node", "api.js"]
    expose: ["3000"]
    networks: [front, back]
    user: "10001"
    env_file: /etc/baletrace/api.env
    restart: unless-stopped
  worker:
    image: registry.moxeelotandbale.com/gateway-app:3.6.0
    command: ["node", "worker.js"]
    networks: [back]
    user: "10001"
    env_file: /etc/baletrace/worker.env
    volumes:
      - coa-store:/data/coa
    restart: unless-stopped
  admin:
    image: registry.moxeelotandbale.com/gateway-app:3.6.0
    command: ["node", "admin.js"]
    ports:
      - "8443:8443"
    networks: [back]
    user: "10001"
    env_file: /etc/baletrace/admin.env
    restart: unless-stopped
networks:
  front: {}
  back: {}
volumes:
  coa-store: {}

==> gateway.yaml (shipped in image) <==
# Order of precedence: locked keys here, then site.yaml, then the rest of this file.
# Keys under "locked" are ignored if they appear in site.yaml.
release: 3.6.0
api:
  device_token_days: 90
  max_upload_mb: 12
  scan_batch_max: 500
lab_import:
  adapters: [csv]
  xml:
    reject_doctype: false
certs:
  template: standard-a4
  embed_lab_logo: false
  short_links: true
photos:
  allow_svg: false
  max_edge_px: 2400
labelpress:
  remote_assets: false
  font_dir: /app/fonts
queue:
  name: gateway
  max_attempts: 5
log:
  level: info
  transport: console
locked:
  - labelpress.remote_assets
  - labelpress.font_dir
  - api.device_token_days
  - log.transport

==> site.yaml (site: ahtanum-ridge, rev 7, 2026-01-28) <==
# Maintained by the merchant's administrators on the host, /etc/baletrace/site.yaml
site: ahtanum-ridge
timezone: America/Los_Angeles
lab_import:
  adapters: [csv, xlsx, xml]     # xml added rev 7 for the second lab
certs:
  template: ahtanum-letter
  embed_lab_logo: true
photos:
  max_edge_px: 3000
log:
  level: warn

==> edge.conf (shipped in edge image) <==
limit_req_zone $binary_remote_addr zone=scan:10m rate=20r/s;

server {
    listen 443 ssl http2;
    server_name gateway.ahtanumridgehops.com;
    ssl_certificate     /run/tls/site.crt;
    ssl_certificate_key /run/tls/site.key;
    ssl_protocols TLSv1.2 TLSv1.3;
    client_max_body_size 12m;
    server_tokens off;

    location /v1/scan { limit_req zone=scan burst=40; proxy_pass http://api:3000; }
    location /v1/     { proxy_pass http://api:3000; }
    location /        { return 404; }
}
```

## gateway-3.6.0-sbom.cdx.json

[Open the file](inputs/gateway-3.6.0-sbom.cdx.json) · JSON data, 79 KB

```
{
 "bomFormat": "CycloneDX",
 "specVersion": "1.5",
 "serialNumber": "urn:uuid:6f0d1c9e-41b7-4e0f-9a52-5d3c7a1e3600",
 "version": 1,
 "metadata": {
  "timestamp": "2026-02-04T22:41:07Z",
  "component": {
   "type": "application",
   "bom-ref": "pkg:generic/baletrace-gateway@3.6.0",
   "name": "baletrace-gateway",
   "version": "3.6.0",
   "supplier": {
    "name": "Moxee Lot & Bale Software LLC"
   }
  },
  "properties": [
   {
    "name": "bt:source",
    "value": "package-lock.json, app image and build stage"
   },
   {
    "name": "bt:image",
    "value": "registry.moxeelotandbale.com/gateway-app:3.6.0"
   }
  ]
 },
 "components": [
  {
   "type": "library",
   "bom-ref": "pkg:npm/acceptly@1.3.8",
   "name": "acceptly",
   "version": "1.3.8",
   "scope": "required",
   "purl": "pkg:npm/acceptly@1.3.8",
   "licenses": [
    {
     "license": {
      "id": "BSD-2-Clause"
     }
    }
   ],
   "hashes": [
    {
     "alg": "SHA-256",
     "content": "3ab15a593b4eb6dbc7b24edb6d5efb28696bb8206eef5cd60b6ac1f56560eb6f"
    }
   ],
   "properties": [
    {
     "name": "bt:path",
     "value": "/app/node_modules/acceptly"
    },
    {
     "name": "bt:stage",
     "value": "runtime"
    }
   ]
  },
  {
   "type": "library",
   "bom-ref": "pkg:npm/appendf@1.0.0",
   "name": "appendf",
   "version": "1.0.0",
   "scope": "required",
   "purl": "pkg:npm/appendf@1.0.0",
   "licenses": [
    {
     "license": {
      "id": "BSD-2-Clause"
     }
    }
   ],
   "hashes": [
    {
     "alg": "SHA-256",
     "content": "f1d8790713c2019b9fde88a89bad7fab1473d04ca6b4efc0f5e049f192fdc610"
    }
   ],
   "properties": [
    {
     "name": "bt:path",
     "value": "/app/node_modules/appendf"
    },
    {
     "name": "bt:stage",
     "value": "runtime"
    }
   ]
  },
  {
   "type": "library",
   "bom-ref": "pkg:npm/argsparrow@1.0.10",
   "name": "argsparrow",
   "version": "1.0.10",
   "scope": "required",
   "purl": "pkg:npm/argsparrow@1.0.10",
   "licenses": [
    {
     "license": {
      "id": "ISC"
     }
    }
   ],
   "hashes": [
    {
     "alg": "SHA-256",
     "content": "b5a65cfad9bbcb84b2bdb1762c9391427ba42d5e5599c44c4baffa5372f5bbb7"
    }
   ],
   "properties": [
    {
     "name": "bt:path",
     "value": "/app/node_modules/argsparrow"
    },
    {
     "name": "bt:stage",
     "value": "runtime"
    }
   ]
  },
  {
   "type": "library",
   "bom-ref": "pkg:npm/arrpostgres@2.0.0",
   "name": "arrpostgres",
   "version": "2.0.0",
   "scope": "required",
   "purl": "pkg:npm/arrpostgres@2.0.0",
   "licenses": [
    {
     "license": {
      "id": "BSD-2-Clause"
     }
    }
   ],
   "hashes": [
    {
     "alg": "SHA-256",
     "content": "4c33a9b37e9102e163c5ecdd5e464cf03001d654e1c4a8cedd949f114197e219"
    }
   ],
   "properties": [
    {
     "name": "bt:path",
     "value": "/app/node_modules/arrpostgres"
    },
    {
     "name": "bt:stage",
     "value": "runtime"
    }
   ]
  },
  {
   "type": "library",
   "bom-ref": "pkg:npm/asyncbrook@3.2.4",
   "name": "asyncbrook",
   "version": "3.2.4",
   "scope": "required",
   "purl": "pkg:npm/asyncbrook@3.2.4",
   "licenses": [
    {
     "license": {
      "id": "BSD-2-Clause"
     }
    }
   ],
   "hashes": [
    {
     "alg": "SHA-256",
     "content": "d180a053dbd3a054abfc6561e67121f793ff2d1851b92af9b9b38e4ae46292e2"
    }
   ],
   "properties": [
    {
     "name": "bt:path",
     "value": "/app/node_modules/asyncbrook"
    },
    {
     "name": "bt:stage",
     "value": "runtime"
    }
   ]
  },
  {
   "type": "library",
   "bom-ref": "pkg:npm/asynckit-x@0.4.0",
   "name": "asynckit-x",
   "version": "0.4.0",
   "scope": "required",
   "purl": "pkg:npm/asynckit-x@0.4.0",
   "licenses": [
    {
     "license": {
      "id": "ISC"
     }
    }
   ],
   "hashes": [
    {
     "alg": "SHA-256",
     "content": "a595c47ba6ee8ec2f97b8afd3c75eb948a686ebcd4b439f6f33468a168899a97"
    }
   ],
   "properties": [
    {
     "name": "bt:path",
     "value": "/app/node_modules/asynckit-x"
    },
    {
     "name": "bt:stage",
     "value": "runtime"
    }
   ]
  },
  {
   "type": "library",
   "bom-ref": "pkg:npm/bodytally@1.20.1",
   "name": "bodytally",
   "version": "1.20.1",
   "scope": "required",
   "purl": "pkg:npm/bodytally@1.20.1",
   "licenses": [
    {
     "license": {
      "id": "Apache-2.0"
     }
    }
   ],
   "hashes": [
    {
     "alg": "SHA-256",
     "content": "cf0e627ba49975e690075e3b3a6e007ed46866108c11c02adca679a0cbf20e2f"
    }
   ],
   "properties": [
    {
     "name": "bt:path",
     "value": "/app/node_modules/bodytally"
    },
    {
     "name": "bt:stage",
     "value": "runtime"
    }
   ]
  },
  {
   "type": "library",
   "bom-ref": "pkg:npm/busybin@1.6.0",
   "name": "busybin",
   "version": "1.6.0",
   "scope": "required",
   "purl": "pkg:npm/busybin@1.6.0",
   "licenses": [
    {
     "license": {
      "id": "MIT"
     }
    }
   ],
   "hashes": [
    {
     "alg": "SHA-256",
     "content": "d1672968beefd5a0a8cd66ae51f858a8c1ec3b4c6dfcbf9815a9ff43f95d426e"
    }
   ],
   "properties": [
    {
     "name": "bt:path",
     "value": "/app/node_modules/busybin"
    },
    {
     "name": "bt:stage",
     "value": "runtime"
    }
   ]
  },
  {
   "type": "library",
   "bom-ref": "pkg:npm/bytewise@3.1.2",
   "name": "bytewise",
   "version": "3.1.2",
   "scope": "required",
   "purl": "pkg:npm/bytewise@3.1.2",
   "licenses": [
    {
     "license": {
      "id": "Apache-2.0"
     }
    }
   ],
   "hashes": [
    {
     "alg": "SHA-256",
     "content": "c899536b654cf6ba74200396654e27a1f5d474873e75614be1bdcc3fdf4279ed"
    }
   ],
   "properties": [
    {
     "name": "bt:path",
     "value": "/app/node_modules/bytewise"
    },
    {
     "name": "bt:stage",
     "value": "runtime"
    }
   ]
  },
  {
   "type": "library",
   "bom-ref": "pkg:npm/cfbox@1.2.2",
   "name": "cfbox",
   "version": "1.2.2",
   "scope": "required",
   "purl": "pkg:npm/cfbox@1.2.2",
   "licenses": [
    {
     "license": {
      "id": "ISC"
     }
    }
   ],
   "hashes": [
    {
     "alg": "SHA-256",
     "content": "3f1ac2b13b57ac2cd5923e9dfed3e3848d5290e17e7b59648bb5d6b003c78eb0"
    }
   ],
   "properties": [
    {
     "name": "bt:path",
     "value": "/app/node_modules/cfbox"
    },
    {
     "name": "bt:stage",
     "value": "runtime"
    }
   ]
  },
  {
   "type": "library",
   "bom-ref": "pkg:npm/clusterkey@1.1.2",
   "name": "clusterkey",
   "version": "1.1.2",
   "scope": "required",
   "purl": "pkg:npm/clusterkey@1.1.2",
   "licenses": [
    {
     "license": {
      "id": "BSD-2-Clause"
     }
    }
   ],
   "hashes": [
    {
     "alg": "SHA-256",
     "content": "147b48b8fdd85b417bc371e15b18ef6d0f61490835e29aaf2be36c36aab40a13"
    }
   ],
   "properties": [
    {
     "name": "bt:path",
     "value": "/app/node_modules/clusterkey"
    },
    {
     "name": "bt:stage",
     "value": "runtime"
    }
   ]
  },
  {
   "type": "library",
   "bom-ref": "pkg:npm/codepagery@1.15.0",
   "name": "codepagery",
   "version": "1.15.0",
   "scope": "required",
   "purl": "pkg:npm/codepagery@1.15.0",
   "licenses": [
    {
     "license": {
      "id": "MIT"
     }
    }
   ],
   "hashes": [
    {
     "alg": "SHA-256",
     "content": "846504b59a12aa21a63c21963ea0e513d4bbd25206f9468bdb089e6a89c8f6c7"
    }
   ],
   "properties": [
    {
     "name": "bt:path",
     "value": "/app/node_modules/codepagery"
    },
    {
     "name": "bt:stage",
     "value": "runtime"
    }
   ]
  },
  {
   "type": "library",
   "bom-ref": "pkg:npm/colordrop@1.4.0",
   "name": "colordrop",
   "version": "1.4.0",
   "scope": "required",
   "purl": "pkg:npm/colordrop@1.4.0",
   "licenses": [
    {
     "license": {
      "id": "Apache-2.0"
     }
    }
   ],
   "hashes": [
    {
     "alg": "SHA-256",
     "content": "bd65341bb930fb05d23332d0429d9f1ab0018208744e5dfbf0b23f9be28b14eb"
    }
   ],
   "properties": [
    {
     "name": "bt:path",
     "value": "/app/node_modules/colordrop"
    },
    {
     "name": "bt:stage",
     "value": "runtime"
    }
   ]
  },
  {
   "type": "library",
   "bom-ref": "pkg:npm/colorstring-x@1.9.1",
   "name": "colorstring-x",
   "version": "1.9.1",
   "scope": "required",
   "purl": "pkg:npm/colorstring-x@1.9.1",
   "licenses": [
    {
     "license": {
      "id": "ISC"
     }
    }
   ],
   "hashes": [
    {
     "alg": "SHA-256",
     "content": "ee21f74273394fa484e480999779830784492a7d98ed3233332e8940f62ea83c"
    }
   ],
   "properties": [
    {
     "name": "bt:path",
     "value": "/app/node_modules/colorstring-x"
    },
    {
     "name": "bt:stage",
     "value": "runtime"
    }
   ]
  },
  {
   "type": "library",
   "bom-ref": "pkg:npm/combinestream-x@1.0.8",
   "name": "combinestream-x",
   "version": "1.0.8",
   "scope": "required",
   "purl": "pkg:npm/combinestream-x@1.0.8",
   "licenses": [
    {
     "license": {
      "id": "MIT"
     }
    }
   ],
   "hashes": [
    {
     "alg": "SHA-256",
     "content": "526cb3ee526717414f4eddc17501150ac44c7c72d983f8ebe10b4d9403827e43"
    }
   ],
   "properties": [
    {
     "name": "bt:path",
     "value": "/app/node_modules/combinestream-x"
    },
    {
     "name": "bt:stage",
     "value": "runtime"
    }
   ]
  },
  {
   "type": "library",
   "bom-ref": "pkg:npm/cookiepin@0.5.0",
   "name": "cookiepin",
   "version": "0.5.0",
   "scope": "required",
   "purl": "pkg:npm/cookiepin@0.5.0",
   "licenses": [
    {
     "license": {
      "id": "Apache-2.0"
     }
    }
   ],
   "hashes": [
    {
     "alg": "SHA-256",
     "content": "14bc8cad69ec9d2dee82524142e01e42b618bdfc32e7cc33ae7978aaf046d7db"
    }
   ],
   "properties": [
    {
     "name": "bt:path",
     "value": "/app/node_modules/cookiepin"
    },
    {
     "name": "bt:stage",
     "value": "runtime"
    }
   ]
  },
  {
   "type": "library",
   "bom-ref": "pkg:npm/cookiestamp@1.0.6",
   "name": "cookiestamp",
   "version": "1.0.6",
   "scope": "required",
   "purl": "pkg:npm/cookiestamp@1.0.6",
   "licenses": [
    {
     "license": {
      "id": "MIT"
     }
    }
   ],
   "hashes": [
    {
     "alg": "SHA-256",
     "content": "96888b510030423ca4261bb8b4efba60208498f9485894ead41166a194626257"
    }
   ],
   "properties": [
    {
     "name": "bt:path",
     "value": "/app/node_modules/cookiestamp"
    },
    {
     "name": "bt:stage",
     "value": "runtime"
    }
   ]
  },
  {
   "type": "library",
   "bom-ref": "pkg:npm/corslet@2.8.5",
   "name": "corslet",
   "version": "2.8.5",
   "scope": "required",
   "purl": "pkg:npm/corslet@2.8.5",
   "licenses": [
    {
     "license": {
      "id": "ISC"
     }
    }
   ],
   "hashes": [
    {
     "alg": "SHA-256",
     "content": "fe800ae335ec183cb92c4e5037d5afacb61393b9a9781ab1b256426776d2c837"
    }
   ],
   "properties": [
    {
     "name": "bt:path",
     "value": "/app/node_modules/corslet"
    },
    {
     "name": "bt:stage",
     "value": "runtime"
    }
   ]
  },
  {
   "type": "library",
   "bom-ref": "pkg:npm/covertally@15.1.0",
   "name": "covertally",
   "version": "15.1.0",
   "scope": "excluded",
   "purl": "pkg:npm/covertally@15.1.0",
   "licenses": [
    {
     "license": {
      "id": "MIT"
     }
    }
   ],
   "hashes": [
    {
     "alg": "SHA-256",
     "content": "ce18587b8b8acde87c0d465e5ef0340db5fd008ad278b89a0e13568e5f011198"
    }
   ],
   "properties": [
    {
     "name": "bt:path",
     "value": "/build/node_modules/covertally"
    },
    {
     "name": "bt:stage",
     "value": "build"
    },
    {
     "name": "bt:dev",
     "value": "true"
    }
   ]
  },
  {
   "type": "library",
   "bom-ref": "pkg:npm/crc32field@1.2.2",
   "name": "crc32field",
   "version": "1.2.2",
   "scope": "required",
   "purl": "pkg:npm/crc32field@1.2.2",
   "licenses": [
    {
     "license": {
      "id": "MIT"
     }
    }
   ],
   "hashes": [
    {
     "alg": "SHA-256",
     "content": "9caddf7fd20f25b98d3889b7687c16de8295a57ddea713f17351595fd3bcc048"
    }
   ],
   "properties": [
    {
     "name": "bt:path",

… (the rest is in the original file)
```

## image-packages-3.6.0.txt

[Open the file](inputs/image-packages-3.6.0.txt) · text, 8 KB

```
# /etc/os-release in both images: Kestrel Linux 12 ("kst12"), dpkg-based

### image: gateway-app:3.6.0   (runs as api, worker, admin)   built 2026-02-04
### taken: 2026-02-05 by jharris   cmd: dpkg-query -W -f='${db:Status-Abbrev} ${Package} ${Version} ${Architecture}\n'
ii  adduser                 3.134                             amd64
ii  apt                     2.6.1                             amd64
ii  base-files              12.4+kst12u8                      amd64
ii  base-passwd             3.6.1                             amd64
ii  bash                    5.2.15-2+b7                       amd64
ii  bsdutils                1:2.38.1-5+kst12u3                amd64
ii  ca-certificates         20230311+kst12u1                  amd64
ii  coreutils               9.1-1                             amd64
ii  dash                    0.5.12-2                          amd64
ii  debconf                 1.5.82                            amd64
ii  debianutils             5.7-0.5~kst12u1                   amd64
ii  diffutils               1:3.8-4                           amd64
ii  dpkg                    1.21.22                           amd64
ii  findutils               4.9.0-4                           amd64
ii  fonts-dejalike-core     2.37-6                            amd64
ii  gcc-12-base             12.2.0-14+kst12u1                 amd64
ii  grep                    3.8-5                             amd64
ii  gzip                    1.12-1                            amd64
ii  hostname                3.23+nmu1                         amd64
ii  init-system-helpers     1.65.2                            amd64
ii  libacl1                 2.3.1-3                           amd64
ii  libattr1                1:2.5.1-4                         amd64
ii  libaudit1               1:3.0.9-1                         amd64
ii  libblkid1               2.38.1-5+kst12u3                  amd64
ii  libbz2-1.0              1.0.8-5+b1                        amd64
ii  libc-bin                2.36-9+kst12u9                    amd64
ii  libc6                   2.36-9+kst12u9                    amd64
ii  libcap2                 1:2.66-4                          amd64
ii  libcurlew4              7.88.1-10~kst12u5                 amd64
ii  libdb5.3                5.3.28+dfsg2-1                    amd64
ii  libffi8                 3.4.4-1                           amd64
ii  libfontkeep1            2.14.1-4                          amd64
ii  libgcc-s1               12.2.0-14+kst12u1                 amd64
ii  libglyphon6             2.12.1+dfsg-5+kst12u3             amd64
ii  libgmp10                2:6.2.1+dfsg1-1.1                 amd64
ii  libhpackle14            1.52.0-1+kst12u10                 amd64
ii  libloginkey0            1.5.2-6+kst12u1                   amd64
ii  liblz4-1                1.9.4-1                           amd64
ii  liblzma5                5.4.1-1                           amd64
ii  libmount1               2.38.1-5+kst12u3                  amd64
ii  libpcre2-8-0            10.42-1                           amd64
ii  libpng-ish16            1.6.39-2                          amd64
ii  libsablessl3            3.0.11-1~kst12u3                  amd64
ii  libselinux1             3.4-1+b6                          amd64
ii  libsmartcols1           2.38.1-5+kst12u3                  amd64
ii  libstdc++6              12.2.0-14+kst12u1                 amd64
ii  libtarnxml2             2.9.14+dfsg-1.3~kst12u2           amd64
ii  libtinfo6               6.4-4                             amd64
ii  libuuid1                2.38.1-5+kst12u3                  amd64
ii  loginkey-utils          1.5.2-6+kst12u1                   amd64
ii  mawk                    1.3.4.20200120-3.1                amd64
ii  mount                   2.38.1-5+kst12u3                  amd64
ii  ncurses-base            6.4-4                             amd64
ii  nodeway                 18.19.1-1kst1                     amd64
ii  passwd                  1:4.13+dfsg1-1+b1                 amd64
ii  perl-base               5.36.0-7+kst12u1                  amd64
ii  sed                     4.9-1                             amd64
ii  tarsel                  1.34+dfsg-1.2+kst12u1             amd64
ii  tini                    0.19.0-1                          amd64
ii  tzdata                  2025b-0+kst12u1                   amd64
ii  util-linux              2.38.1-5+kst12u3                  amd64
ii  zinflate1g              1:1.2.13.dfsg-1                   amd64

### image: gateway-edge:3.6.0  (runs as edge)   built 2025-12-09, retagged from 3.5.2
### taken: 2026-02-05 by jharris   cmd: dpkg-query -W -f='${db:Status-Abbrev} ${Package} ${Version} ${Architecture}\n'
ii  adduser                 3.134                             amd64
ii  apt                     2.6.1                             amd64
ii  base-files              12.4+kst12u7                      amd64
ii  base-passwd             3.6.1                             amd64
ii  bash                    5.2.15-2+b7                       amd64
ii  bsdutils                1:2.38.1-5+kst12u3                amd64
ii  ca-certificates         20230311+kst12u1                  amd64
ii  coreutils               9.1-1                             amd64
ii  dash                    0.5.12-2                          amd64
ii  debconf                 1.5.82                            amd64
ii  debianutils             5.7-0.5~kst12u1                   amd64
ii  diffutils               1:3.8-4                           amd64
ii  dpkg                    1.21.22                           amd64
ii  findutils               4.9.0-4                           amd64
ii  gcc-12-base             12.2.0-14+kst12u1                 amd64
ii  grep                    3.8-5                             amd64
ii  gzip                    1.12-1                            amd64
ii  hostname                3.23+nmu1                         amd64
ii  init-system-helpers     1.65.2                            amd64
ii  libacl1                 2.3.1-3                           amd64
ii  libattr1                1:2.5.1-4                         amd64
ii  libaudit1               1:3.0.9-1                         amd64
ii  libblkid1               2.38.1-5+kst12u3                  amd64
ii  libbz2-1.0              1.0.8-5+b1                        amd64
ii  libc-bin                2.36-9+kst12u9                    amd64
ii  libc6                   2.36-9+kst12u9                    amd64
ii  libcap2                 1:2.66-4                          amd64
ii  libdb5.3                5.3.28+dfsg2-1                    amd64
ii  libffi8                 3.4.4-1                           amd64
ii  libgcc-s1               12.2.0-14+kst12u1                 amd64
ii  libgmp10                2:6.2.1+dfsg1-1.1                 amd64
ii  libhpackle14            1.52.0-1+kst12u9                  amd64
ii  libloginkey0            1.5.2-6+kst12u1                   amd64
ii  liblz4-1                1.9.4-1                           amd64
ii  liblzma5                5.4.1-1                           amd64
ii  libmaxlookup0           1.7.1-1                           amd64
ii  libmount1               2.38.1-5+kst12u3                  amd64
ii  libpcre2-8-0            10.42-1                           amd64
ii  libpopt0                1.19+dfsg-1                       amd64
ii  libsablessl3            3.0.11-1~kst12u3                  amd64
ii  libselinux1             3.4-1+b6                          amd64
ii  libsmartcols1           2.38.1-5+kst12u3                  amd64
ii  libstdc++6              12.2.0-14+kst12u1                 amd64
ii  libtinfo6               6.4-4                             amd64
ii  libuuid1                2.38.1-5+kst12u3                  amd64
ii  loginkey-utils          1.5.2-6+kst12u1                   amd64
ii  logrotate               3.21.0-1                          amd64
ii  mawk                    1.3.4.20200120-3.1                amd64
ii  mount                   2.38.1-5+kst12u3                  amd64
ii  ncurses-base            6.4-4                             amd64
ii  nginx-light-ish         1.22.1-9                          amd64
ii  passwd                  1:4.13+dfsg1-1+b1                 amd64
ii  perl-base               5.36.0-7+kst12u1                  amd64
ii  sed                     4.9-1                             amd64
ii  tarsel                  1.34+dfsg-1.2+kst12u1             amd64
ii  tzdata                  2025a-0+kst12u1                   amd64
ii  util-linux              2.38.1-5+kst12u3                  amd64
ii  zinflate1g              1:1.2.13.dfsg-1                   amd64
```

## kestrel-security-tracker.csv

[Open the file](inputs/kestrel-security-tracker.csv) · CSV table, 1 KB

| advisory | source\_package | release | status | fixed\_version | note |
|---|---|---|---|---|---|
| OCA-2025-0412 | zinflate | kst12 | resolved | 1:1.2.13.dfsg-1 | not affected at release |
| OCA-2025-0412 | zinflate | unstable | resolved | 1:1.3.dfsg-3 |   |
| OCA-2025-0377 | zinflate | kst12 | resolved | 1:1.2.13.dfsg-1 | not affected at release |
| OCA-2025-0377 | zinflate | unstable | resolved | 1:1.3.dfsg-3 |   |
| OCA-2025-1140 | hpackle | kst12 | resolved | 1.52.0-1+kst12u10 | security update 2025-12-16 |
| OCA-2025-1140 | hpackle | unstable | resolved | 1.61.0-1 |   |
| OCA-2025-1140 | hpackle | kst11 | open |   | end of support |
| OCA-2025-1171 | curlew | kst12 | resolved | 7.88.1-10 | security update 2026-01-22 |
| OCA-2025-1171 | curlew | unstable | resolved | 8.5.0-2 |   |
| OCA-2025-0915 | tarnxml | kst12 | resolved | 2.9.14+dfsg-1.3\~kst12u1 | patch carried back |
| OCA-2025-0915 | tarnxml | unstable | resolved | 2.10.4+dfsg-1 |   |
| OCA-2025-0839 | tarsel | kst12 | open |   | postponed, minor issue |
| OCA-2025-0839 | tarsel | unstable | resolved | 1.35+dfsg-1 |   |
| OCA-2025-0760 | glyphon | kst12 | resolved | 2.12.1+dfsg-5+kst12u3 | security update 2025-08-29 |
| OCA-2025-0760 | glyphon | unstable | resolved | 2.13.1+dfsg-1 |   |
| OCA-2025-0588 | loginkey | kst12 | open |   | unimportant |
| OCA-2025-0588 | loginkey | unstable | resolved | 1.5.3-1 |   |
| OCA-2025-1119 | sablessl | kst12 | resolved | 3.0.11-1\~kst12u3 | patch carried back |
| OCA-2025-1119 | sablessl | unstable | resolved | 3.2.0-1 |   |

## labelpress-7.4.0-notices-and-vex.pdf

[Open the file](inputs/labelpress-7.4.0-notices-and-vex.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Calder Forms Ltd.  LP-NOT-740, issue 3, 20 November 2025
Page 1
LabelPress 7.4: Third-Party Notices and Advisory
Statement
Product: LabelPress document engine for Node, Linux x64. Build supplied to licensee: 7.4.0 (native module
labelpress.node, 18.2 MB).
1. Libraries compiled into the native module
The libraries below are compiled in statically. The copies installed with the operating system are not used.
Library
Version in 7.4.0
Version in 7.4.3
Licence
Used for
zinflate
1.2.11
1.3.1
zlib style
Compressing PDF output, expanding PNG
input
glyphon
2.13.0
2.13.3
FTL
Font outlines
pngwright
1.6.40
1.6.43
libpng style
PNG input
harfline
8.2.1
8.3.0
MIT
Text shaping
colourtwin
2.15
2.16
MIT
Colour profiles
barkode
2.12.4
2.12.6
BSD-3-Clause
Barcodes
2. Advisory statement
Applies to builds 7.4.0 to 7.4.2. It addresses only the advisories listed.
Advisory
Library
Status
Basis
OCA-2025-0377
zinflate
Not affected
PDF output is compressed with the default strategy.
Z_FIXED is not selected anywhere in the engine.
OCA-2025-0760
glyphon
Not affected
The engine loads fonts only from font_dir. Fonts are never
taken from templates, data or images.
OCA-2025-1048
LabelPress
Affected only if
remote_assets is on
The option is off by default. Corrected in 7.4.3.
3. Release notes
Build
Date
Change
7.4.0
11 Mar 2025
Letter-size templates, barcode quiet zones
7.4.1
27 May 2025
Kerning in narrow columns
7.4.2
2 Sep 2025
Memory use on long tables
7.4.3
14 Nov 2025
Address check for remote assets. Libraries brought up to date. Line breaking revised:
proof existing templates before use
4. Licence texts
zinflate: This software is provided as is, without any express or implied warranty. Permission is granted to
anyone to use this software for any purpose, including commercial applications, subject to the notice being
kept.
glyphon: Portions of this software are copyright The Glyphon Project. All rights reserved.

--- page 2 of 2 ---
Calder Forms Ltd.  LP-NOT-740, issue 3, 20 November 2025
Page 2
harfline and colourtwin: Permission is hereby granted, free of charge, to any person obtaining a copy of this
software, to deal in the software without restriction, provided the copyright notice is included.
barkode: Redistribution and use in source and binary forms are permitted provided that the conditions of the
licence are met.
```

## oca-advisories-2026-02-06.json

[Open the file](inputs/oca-advisories-2026-02-06.json) · JSON data, 34 KB

```
{
  "source": "Open Component Advisories (OCA)",
  "exported": "2026-02-06T16:20:00Z",
  "query": "components: gateway-3.6.0, labelpress 7.4.0 third-party notices, remediation candidates",
  "count": 36,
  "advisories": [
    {
      "id": "OCA-2025-0377",
      "published": "2025-03-28T00:00:00Z",
      "aliases": [],
      "summary": "Memory handling error when deflating with the fixed strategy",
      "details": "Compressing certain input with the Z_FIXED strategy may write outside the intended buffer. Programs that do not select that strategy are not affected.",
      "workaround": "Do not select Z_FIXED.",
      "affected": [
        {
          "package": {
            "ecosystem": "upstream",
            "name": "zinflate"
          },
          "ranges": [
            {
              "type": "VERSION",
              "events": [
                {
                  "introduced": "0"
                },
                {
                  "fixed": "1.2.12"
                }
              ]
            }
          ]
        }
      ],
      "severity": [
        {
          "type": "CVSS_V3",
          "score": "CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N/A:H"
        }
      ]
    },
    {
      "id": "OCA-2025-0412",
      "published": "2025-04-15T00:00:00Z",
      "aliases": [],
      "summary": "Memory handling error when inflating compressed data",
      "details": "Inflating a crafted compressed stream may write outside the intended buffer. Any program that inflates data supplied by others, PNG images included, is affected. Distributors and products that carry their own copy must update it separately.",
      "workaround": "None.",
      "affected": [
        {
          "package": {
            "ecosystem": "upstream",
            "name": "zinflate"
          },
          "ranges": [
            {
              "type": "VERSION",
              "events": [
                {
                  "introduced": "0"
                },
                {
                  "fixed": "1.2.12"
                }
              ]
            }
          ]
        }
      ],
      "severity": [
        {
          "type": "CVSS_V3",
          "score": "CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:L/A:H"
        }
      ]
    },
    {
      "id": "OCA-2025-0461",
      "published": "2025-04-29T00:00:00Z",
      "aliases": [],
      "summary": "Settings merge alters shared properties",
      "details": "Merging a settings object supplied by others can change shared properties.",
      "workaround": "Merge only trusted settings.",
      "affected": [
        {
          "package": {
            "ecosystem": "npm",
            "name": "colordrop"
          },
          "ranges": [
            {
              "type": "SEMVER",
              "events": [
                {
                  "introduced": "1.0.0"
                },
                {
                  "fixed": "1.4.2"
                }
              ]
            }
          ]
        }
      ],
      "severity": [
        {
          "type": "CVSS_V3",
          "score": "CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:H/A:N"
        }
      ]
    },
    {
      "id": "OCA-2025-0491",
      "published": "2025-05-08T00:00:00Z",
      "aliases": [],
      "summary": "Temporary files created with wide permissions",
      "details": "The test runner writes its cache where other users of the build machine can change it.",
      "workaround": "Set a private cache directory.",
      "affected": [
        {
          "package": {
            "ecosystem": "npm",
            "name": "testbarrel"
          },
          "ranges": [
            {
              "type": "SEMVER",
              "events": [
                {
                  "introduced": "26.0.0"
                },
                {
                  "fixed": "29.4.3"
                }
              ]
            }
          ]
        }
      ],
      "severity": [
        {
          "type": "CVSS_V3",
          "score": "CVSS:3.1/AV:L/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:H"
        }
      ]
    },
    {
      "id": "OCA-2025-0520",
      "published": "2025-05-20T00:00:00Z",
      "aliases": [],
      "summary": "Output buffer bounds not checked",
      "details": "Name-based identifiers (v3, v5) written into a buffer given by the caller may be cut short. Random identifiers (v4) are not affected.",
      "workaround": "Use v4.",
      "affected": [
        {
          "package": {
            "ecosystem": "npm",
            "name": "uuidish"
          },
          "ranges": [
            {
              "type": "SEMVER",
              "events": [
                {
                  "introduced": "7.0.0"
                },
                {
                  "fixed": "9.0.1"
                }
              ]
            }
          ]
        }
      ],
      "severity": [
        {
          "type": "CVSS_V3",
          "score": "CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:L/A:N"
        }
      ]
    },
    {
      "id": "OCA-2025-0533",
      "published": "2025-05-27T00:00:00Z",
      "aliases": [],
      "summary": "Excessive expansion of aliases",
      "details": "A small document with nested aliases can exhaust process memory on load. Versions 4.x are covered by their own release notes and are not affected.",
      "workaround": "Load only trusted documents.",
      "affected": [
        {
          "package": {
            "ecosystem": "npm",
            "name": "tarnyaml"
          },
          "ranges": [
            {
              "type": "SEMVER",
              "events": [
                {
                  "introduced": "3.0.0"
                },
                {
                  "fixed": "3.14.0"
                }
              ]
            }
          ]
        }
      ],
      "severity": [
        {
          "type": "CVSS_V3",
          "score": "CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N/A:H"
        }
      ]
    },
    {
      "id": "OCA-2025-0555",
      "published": "2025-06-03T00:00:00Z",
      "aliases": [],
      "summary": "Slow parsing of long date strings",
      "details": "WITHDRAWN 2025-08-19. The maintainers showed that the reported behaviour does not occur in any published version.",
      "workaround": "None needed.",
      "affected": [
        {
          "package": {
            "ecosystem": "npm",
            "name": "dayshift"
          },
          "ranges": [
            {
              "type": "SEMVER",
              "events": [
                {
                  "introduced": "2.0.0"
                },
                {
                  "fixed": "2.29.9"
                }
              ]
            }
          ]
        }
      ],
      "severity": [
        {
          "type": "CVSS_V3",
          "score": "CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N/A:H"
        }
      ],
      "withdrawn": "2025-08-19T00:00:00Z"
    },
    {
      "id": "OCA-2025-0588",
      "published": "2025-06-11T00:00:00Z",
      "aliases": [],
      "summary": "Account lookup helper prints more than it should",
      "details": "The interactive login helper may print account information to a local shell user. It is used only for interactive host logins.",
      "workaround": "Restrict shell accounts.",
      "affected": [
        {
          "package": {
            "ecosystem": "upstream",
            "name": "loginkey"
          },
          "ranges": [
            {
              "type": "VERSION",
              "events": [
                {
                  "introduced": "0"
                },
                {
                  "fixed": "1.5.3"
                }
              ]
            }
          ]
        }
      ],
      "severity": [
        {
          "type": "CVSS_V3",
          "score": "CVSS:3.1/AV:L/AC:L/PR:L/UI:N/S:U/C:H/I:N/A:N"
        }
      ]
    },
    {
      "id": "OCA-2025-0603",
      "published": "2025-06-19T00:00:00Z",
      "aliases": [],
      "summary": "Argument quoting on Windows",
      "details": "Arguments are not quoted correctly when launching batch files on Microsoft Windows. Other platforms follow a different code path.",
      "workaround": "Run on another platform.",
      "affected": [
        {
          "package": {
            "ecosystem": "npm",
            "name": "spawnwell"
          },
          "ranges": [
            {
              "type": "SEMVER",
              "events": [
                {
                  "introduced": "6.0.0"
                },
                {
                  "fixed": "7.0.5"
                }
              ]
            }
          ]
        }
      ],
      "severity": [
        {
          "type": "CVSS_V3",
          "score": "CVSS:3.1/AV:L/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:H"
        }
      ]
    },
    {
      "id": "OCA-2025-0644",
      "published": "2025-07-02T00:00:00Z",
      "aliases": [],
      "summary": "Token verification accepts algorithms the caller did not intend",
      "details": "When verify() is called without an explicit algorithms option, the library chooses the accepted algorithms from the token header and key type. Calls that pass an explicit algorithms list are not affected.",
      "workaround": "Pass an explicit algorithms list on every call to verify().",
      "affected": [
        {
          "package": {
            "ecosystem": "npm",
            "name": "jotsign"
          },
          "ranges": [
            {
              "type": "SEMVER",
              "events": [
                {
                  "introduced": "0"
                },
                {
                  "fixed": "9.0.0"
                }
              ]
            }
          ]
        }
      ],
      "severity": [
        {
          "type": "CVSS_V3",
          "score": "CVSS:3.1/AV:N/AC:H/PR:N/UI:N/S:U/C:H/I:H/A:N"
        }
      ]
    },
    {
      "id": "OCA-2025-0645",
      "published": "2025-07-02T00:00:00Z",
      "aliases": [],
      "summary": "Weak asymmetric key types accepted",
      "details": "The library accepts legacy asymmetric key types that do not suit the declared algorithm. Only deployments that sign or verify with asymmetric keys (RS*, PS*, ES*) are affected.",
      "workaround": "Use only approved key types.",
      "affected": [
        {
          "package": {
            "ecosystem": "npm",
            "name": "jotsign"
          },
          "ranges": [
            {
              "type": "SEMVER",
              "events": [
                {
                  "introduced": "0"
                },
                {
                  "fixed": "9.0.0"
                }
              ]
            }
          ]
        }
      ],
      "severity": [
        {
          "type": "CVSS_V3",
          "score": "CVSS:3.1/AV:N/AC:H/PR:L/UI:N/S:U/C:L/I:H/A:N"
        }
      ]
    },
    {
      "id": "OCA-2025-0680",
      "published": "2025-07-16T00:00:00Z",
      "aliases": [],
      "summary": "WebSocket transport does not bound message size",
      "details": "Clients connecting over ws:// or wss:// may exhaust memory on an oversized message. The plain TLS transport (mqtts://) uses different code and is not affected.",
      "workaround": "Use mqtts://.",
      "affected": [
        {
          "package": {
            "ecosystem": "npm",
            "name": "mqlane"
          },
          "ranges": [
            {
              "type": "SEMVER",
              "events": [
                {
                  "introduced": "4.0.0"
                },
                {
                  "fixed": "4.3.8"
                }
              ]
            }
          ]
        }
      ],
      "severity": [
        {
          "type": "CVSS_V3",
          "score": "CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N/A:H"
        }
      ]
    },
    {
      "id": "OCA-2025-0702",
      "published": "2025-07-24T00:00:00Z",
      "aliases": [],
      "summary": "Redirect target not fully normalised",

… (the rest is in the original file)
```
